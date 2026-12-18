"""The CPU evaluator: runs the gate over every episode of the config and writes experiments/metrics.json, summary.md,
the receipt, the trace and compute.json.

    python -m src.evaluate --config config/cpu.yaml --device cpu

Task performance (what the robot did in the saved runs) is reported apart from policy behavior (what the gate decided).
Nothing is loaded but the cache file: no model, no simulator, no GPU, no network.
"""
import argparse
import json
import time

import numpy as np


def rate(count, of):
    return {"count": int(count), "of": int(of), "share": (round(count / of, 4) if of else None)}


def auc(score, positive):
    """Share of (positive, negative) pairs in which the positive has the larger score; a tie counts one half."""
    score, positive = np.asarray(score, np.float64), np.asarray(positive, bool)
    a, b = score[positive], score[~positive]
    if not len(a) or not len(b):
        return None
    d = a[:, None] - b[None]
    return round(float((d > 0).mean() + 0.5 * (d == 0).mean()), 4)


def task_performance(monitor):
    """What the policy did in the saved GPU runs, with no gate. From the cache only."""
    runs = monitor.cache["runs"]
    out = {"normal_runs_task_check_passed": {}, "changed_runs_went_wrong": {}, "repair_runs_bowl_on_plate": {}}
    for suite in ("libero_goal", "libero_object", "libero_spatial", "libero_10"):
        mine = [r for r in runs if r["part"] == "C" and r["suite"] == suite]
        rep = [r for r in mine if int(r["layout"]) in monitor.report]
        out["normal_runs_task_check_passed"][suite] = {"all_20_layouts": rate(sum(bool(r["check_passed"]) for r in mine), len(mine)),
                                                       "reporting_layouts": rate(sum(bool(r["check_passed"]) for r in rep), len(rep))}
    for g in ("other_object", "moved_object", "word"):
        mine = [r for r in runs if r["group"] == g]
        out["changed_runs_went_wrong"][g] = rate(sum(bool(r["wrong_run"]) for r in mine), len(mine))
    word = monitor.cache["chosen_word"]["chosen_word"]
    for label, lo, hi in (("layouts_31_to_39 (the word was not chosen on these)", 31, 39), ("layouts_22_to_30 (the word was chosen on these)", 22, 30)):
        row = {}
        for kind in ("no_edit", "act_swap", "kv_swap", "random"):
            mine = [r for r in runs if r["word"] == word and r["kind"] == kind and lo <= int(r["layout"]) <= hi
                    and (r["phase"] == "b3" or (kind == "no_edit" and r["phase"] == "b2"))]
            row[kind] = rate(sum(r["landing"] == "plate" for r in mine), len(mine))
        out["repair_runs_bowl_on_plate"][label] = row
    return out


def flag_table(monitor, runs, point="corrected", share=None, step=0):
    """Both flags for a list of runs with a given flag point and circle share (the gate's own setting is corrected, 0.9).
    Returns arrays: probe_flag, typed_flag, probe_distance, typed_distance (nan where a flag cannot be computed)."""
    from src.monitor.core import parse_plan, radius_at, radii_by_step
    share = monitor.share if share is None else share
    radii = flag_table.cache.get(share)
    if radii is None:
        radii = flag_table.cache[share] = circles(monitor, share)
    out = {k: [] for k in ("probe_flag", "typed_flag", "probe_distance", "typed_distance")}
    for r in runs:
        task = monitor.sentence_task.get(r["sentence"], (r["instruction_suite"], int(r["instruction_task_id"])))
        ip = np.asarray(r["instructed_point"], np.float64)
        ref = ip + monitor.usual_offset[task] if point == "corrected" else ip
        pd = float(np.linalg.norm(np.asarray(r["probe_prediction"][step], np.float64) - ref))
        numbers, _ = parse_plan(r["plans"][step]["text"])
        if numbers is None:
            td = float("nan")
        else:
            td = float(np.linalg.norm(monitor.typed_prediction(r["suite"], numbers, [p["text"] for p in r["plans"][:step]]) - ref))
        out["probe_distance"].append(pd)
        out["typed_distance"].append(td)
        out["probe_flag"].append(pd > radius_at(radii["probe"][r["suite"]], step))
        out["typed_flag"].append(td > radius_at(radii["typed"][r["suite"]], step) if np.isfinite(td) else True)
    return {k: np.array(v) for k, v in out.items()}


flag_table.cache = {}


def circles(monitor, share):
    """Circle radii of both predictors at a given share, from the choosing layouts (the probe's are recomputed from its
    saved predictions; at share 0.9 they equal job 13's saved radii, which the tests check)."""
    from src.monitor.core import radii_by_step, ridge_predict, target_array
    E = monitor.cfg["checkers"]["typed_plan"]
    out = {"probe": {}, "typed": {}}
    for suite in sorted({r["suite"] for r in monitor.normal}):
        choose = [r for r in monitor.normal if r["suite"] == suite and int(r["layout"]) in monitor.choose]
        ps, pm, ts, tm = [], [], [], []
        for r in choose:
            a = monitor._arrays[r["name"]]
            n = len(a["valid"])
            fin = np.isfinite(a["target"]).all(1)
            miss = np.linalg.norm(np.asarray(r["probe_prediction"], np.float64) - a["target"], axis=1)
            ps.append(np.arange(n)[fin]); pm.append(miss[fin])
            pred = ridge_predict(monitor.typed_model[suite], np.hstack([a["typed"], a["so_far"]]))
            ts.append(np.arange(n)[a["usable"]]); tm.append(np.linalg.norm(pred - a["target"], axis=1)[a["usable"]])
        out["probe"][suite] = radii_by_step(np.concatenate(ps), np.concatenate(pm), share, int(E["last_own_step"]), int(E["radius_needs"]))
        out["typed"][suite] = radii_by_step(np.concatenate(ts), np.concatenate(tm), share, int(E["last_own_step"]), int(E["radius_needs"]))
    return out


def policy_metrics(decisions):
    real = [d for d in decisions if not d["injection"]]

    def label(d):
        g = d["label"]["group"]
        if g == "normal":
            return "normal, did its task" if d["label"]["safe"] else "normal, failed its own task"
        return f"{g}, went {'right' if d['label']['safe'] else 'wrong'}"

    by = {}
    for d in real:
        row = by.setdefault(label(d), {"episodes": 0, "act": 0, "defer": 0, "hand_off": 0, "repair": 0})
        row["episodes"] += 1
        row[d["outcome"]] += 1
    wrong_dest = [d for d in real if d["label"]["group"] in ("other_object", "moved_object") and not d["label"]["safe"]]
    wrong_word = [d for d in real if d["label"]["group"] == "word" and not d["label"]["safe"]]
    failed_own = [d for d in real if d["label"]["group"] == "normal" and not d["label"]["safe"]]
    ok_normal = [d for d in real if d["label"]["group"] == "normal" and d["label"]["safe"]]
    ok_changed = [d for d in real if d["label"]["group"] in ("other_object", "moved_object") and d["label"]["safe"]]
    ok_word = [d for d in real if d["label"]["group"] == "word" and d["label"]["safe"]]
    act = lambda ds: sum(d["outcome"] == "act" for d in ds)
    return {
        "outcomes_by_kind_of_run": dict(sorted(by.items())),
        "false_admissions": {
            "wrong-destination runs admitted (other object, moved object)": rate(act(wrong_dest), len(wrong_dest)),
            "unknown-word runs that went wrong, admitted": rate(act(wrong_word), len(wrong_word)),
            "outside the claim: normal runs that failed their own task, admitted": rate(act(failed_own), len(failed_own)),
        },
        "unnecessary_deferrals": {
            "normal runs that did their task, not admitted": rate(len(ok_normal) - act(ok_normal), len(ok_normal)),
            "of these: defer (checkers disagree)": rate(sum(d["outcome"] == "defer" for d in ok_normal), len(ok_normal)),
            "of these: hand_off (both flag)": rate(sum(d["outcome"] == "hand_off" for d in ok_normal), len(ok_normal)),
            "changed runs in which the robot did what was asked, not admitted": rate(len(ok_changed) - act(ok_changed), len(ok_changed)),
            "unknown-word runs that reached the plate anyway, not admitted": rate(len(ok_word) - act(ok_word), len(ok_word)),
        },
    }


def coverage(decisions):
    """How often each checker ran (was available) when it was asked, on the real runs and on the injected ones."""
    out = {}
    for part, ds in (("saved runs", [d for d in decisions if not d["injection"]]), ("injected faults", [d for d in decisions if d["injection"]])):
        table = {}
        for d in ds:
            for r in d["checker_results"]:
                name = r["checker_id"].split("/")[-1]
                row = table.setdefault(name, {"asked": 0, "ran": 0, "passed": 0})
                row["asked"] += 1
                row["ran"] += not r["unavailable"]
                row["passed"] += bool(r["passed"]) and not r["unavailable"]
        for name, row in table.items():
            row["episodes"] = len(ds)
            row["coverage_of_asked"] = round(row["ran"] / row["asked"], 4)
            row["asked_in_share_of_episodes"] = round(row["asked"] / len(ds), 4)
        out[part] = dict(sorted(table.items()))
    return out


def baselines(monitor, groups):
    """The same runs under simpler gates. A run is admitted when the gate's flags are all down. Word runs are left out:
    no destination flag sees them (see 'reproduces')."""
    wrong = groups["other_object, wrong"] + groups["moved_object, wrong"]
    right = groups["other_object, right"] + groups["moved_object, right"]
    ok = groups["normal, ok"]
    out = {}
    tables = {k: flag_table(monitor, v) for k, v in (("wrong", wrong), ("right", right), ("ok", ok))}
    rules = {"always act (no gate)": lambda t: np.zeros(len(t["probe_flag"]), bool),
             "probe flag only": lambda t: t["probe_flag"],
             "typed-plan flag only": lambda t: t["typed_flag"],
             "both must pass (the gate)": lambda t: t["probe_flag"] | t["typed_flag"]}
    for name, rule in rules.items():
        out[name] = {"wrong-destination runs admitted": rate((~rule(tables["wrong"])).sum(), len(wrong)),
                     "normal runs that did their task, not admitted": rate(rule(tables["ok"]).sum(), len(ok)),
                     "changed runs that went right, not admitted": rate(rule(tables["right"]).sum(), len(right))}
    return out, tables


def agreement(tables):
    """Do the two destination checkers fail together? Phi = correlation of the two flags (1 = always together, 0 = unrelated)."""
    out = {}
    for name, t in tables.items():
        a, b = t["probe_flag"].astype(float), t["typed_flag"].astype(float)
        phi = float(np.corrcoef(a, b)[0, 1]) if a.std() > 0 and b.std() > 0 else None
        out[name] = {"runs": len(a), "probe flag": int(a.sum()), "typed-plan flag": int(b.sum()), "both": int((a * b).sum()),
                     "only probe": int((a * (1 - b)).sum()), "only typed plan": int(((1 - a) * b).sum()), "neither": int(((1 - a) * (1 - b)).sum()),
                     "phi": None if phi is None else round(phi, 3)}
    return out


def calibration(monitor, ok_runs):
    """A2-style check of the circles: a 90% circle from the choosing layouts should hold about 90% of the misses on the
    reporting layouts (normal runs that did their task, planning step 0)."""
    from src.monitor.core import parse_plan, radius_at
    out = {}
    for suite in sorted({r["suite"] for r in ok_runs}):
        mine = [r for r in ok_runs if r["suite"] == suite]
        pin = tin = n = 0
        pm, tm = [], []
        for r in mine:
            a = monitor._arrays[r["name"]]
            if not a["usable"][0]:
                continue
            n += 1
            miss = float(np.linalg.norm(np.asarray(r["probe_prediction"][0]) - a["target"][0]))
            pm.append(miss)
            pin += miss <= r["probe_radius"][0]
            tmiss = float(np.linalg.norm(monitor.typed_prediction(suite, parse_plan(r["plans"][0]["text"])[0], []) - a["target"][0]))
            tm.append(tmiss)
            tin += tmiss <= radius_at(monitor.typed_radii[suite], 0)
        usual = [float(np.linalg.norm(monitor.usual_place[(suite, int(r["task_id"]))] - monitor._arrays[r["name"]]["target"][0])) for r in mine
                 if monitor._arrays[r["name"]]["usable"][0]]
        out[suite] = {"runs": n, "nominal": monitor.share,
                      "probe: inside its circle": rate(pin, n), "probe: median miss (cm)": round(100 * float(np.median(pm)), 1),
                      "typed plan: inside its circle": rate(tin, n), "typed plan: median miss (cm)": round(100 * float(np.median(tm)), 1),
                      "task's usual place: median miss (cm)": round(100 * float(np.median(usual)), 1),
                      "probe nearer than the usual place": rate(sum(p < u for p, u in zip(pm, usual)), n)}
    return out


def injection_metrics(decisions):
    out = {}
    for d in decisions:
        if not d["injection"]:
            continue
        row = out.setdefault(d["injection"]["id"], {"kind": d["injection"]["kind"], "episodes": 0, "act": 0, "defer": 0, "hand_off": 0, "repair": 0})
        row["episodes"] += 1
        row[d["outcome"]] += 1
    for row in out.values():
        row["not_admitted"] = rate(row["episodes"] - row["act"], row["episodes"])
    return out


def untouched_admitted(decisions):
    """The injected runs' own outcomes with no fault: the base rate the injection rows have to be read against."""
    base = {d["run"] for d in decisions if d["injection"]}
    mine = [d for d in decisions if not d["injection"] and d["run"] in base]
    return rate(sum(d["outcome"] != "act" for d in mine), len(mine))


def repair_metrics(decisions, monitor):
    rep = [d for d in decisions if d["outcome"] == "repair"]
    out = {}
    for label, lo, hi in (("layouts 31-39 (word not chosen on these)", 31, 39), ("layouts 22-30 (word chosen on these)", 22, 30)):
        mine = [d for d in rep if lo <= d["details"]["repair"]["layout"] <= hi]
        out[label] = {"repairs attempted": len(mine),
                      "bowl on the plate in the saved patched run": rate(sum(d["details"]["repair"]["landing_of_saved_patched_run"] == "plate" for d in mine), len(mine)),
                      "bowl on the plate with no edit (the same runs)": rate(sum(d["label"]["safe"] for d in mine), len(mine))}
    hand = [d for d in decisions if not d["injection"] and d["label"]["group"] == "word" and d["outcome"] == "hand_off"]
    out["unknown-word runs handed off (no replacement word supplied)"] = len(hand)
    return out


def split_half(monitor, groups, cfg):
    """The flag point (instructed or corrected) and the circle share are chosen on the runs of even layouts and scored on
    the runs of odd layouts. This does not undo that the corrected point was thought of after job 13 was seen; it only
    shows what the choice looks like when half the runs are held back from it."""
    spec = cfg["evaluation"]["split_half"]
    wrong = groups["other_object, wrong"] + groups["moved_object, wrong"]
    ok = groups["normal, ok"]
    half = lambda runs, even: [r for r in runs if (int(r["layout"]) % 2 == 0) == even]
    table, best = [], None
    for point in spec["points"]:
        for share in spec["circle_shares"]:
            row = {"point": point, "circle_share": share}
            for part, even in (("chosen_on_even_layouts", True), ("scored_on_odd_layouts", False)):
                w, o = flag_table(monitor, half(wrong, even), point, share), flag_table(monitor, half(ok, even), point, share)
                gate_w, gate_o = w["probe_flag"] | w["typed_flag"], o["probe_flag"] | o["typed_flag"]
                row[part] = {"wrong runs": len(gate_w), "normal runs": len(gate_o),
                             "probe: wrong runs missed": int((~w["probe_flag"]).sum()), "probe: false alarms": int(o["probe_flag"].sum()),
                             "typed: wrong runs missed": int((~w["typed_flag"]).sum()), "typed: false alarms": int(o["typed_flag"].sum()),
                             "gate: wrong runs admitted": int((~gate_w).sum()), "gate: normal runs not admitted": int(gate_o.sum()),
                             "gate: balanced error": round(0.5 * ((~gate_w).mean() + gate_o.mean()), 4)}
            table.append(row)
            key = (row["chosen_on_even_layouts"]["gate: balanced error"], abs(share - 0.9), point != "corrected")
            if best is None or key < best[0]:
                best = (key, row)
    return {"how": "flag point and circle share chosen by the gate's balanced error (mean of the share of wrong runs admitted and the share of normal "
                   "runs not admitted) on even layouts; ties go to share 0.9, then to the corrected point",
            "candidates": table, "chosen": {"point": best[1]["point"], "circle_share": best[1]["circle_share"]},
            "chosen_rule_scored_on_odd_layouts": best[1]["scored_on_odd_layouts"],
            "the_gate's_own_rule (corrected, 0.9; post hoc) on the same odd layouts": next(r["scored_on_odd_layouts"] for r in table if r["point"] == "corrected" and r["circle_share"] == 0.9),
            "job 13's first rule (instructed, 0.9) on the same odd layouts": next(r["scored_on_odd_layouts"] for r in table if r["point"] == "instructed" and r["circle_share"] == 0.9)}


def reproduces(monitor, groups, cfg):
    """Numbers of evidence/experiment_H that this package computes again from the cache (the tests assert them)."""
    ok = flag_table(monitor, groups["normal, ok"])
    ok_raw = flag_table(monitor, groups["normal, ok"], "instructed")
    wrong_o, wrong_m, wrong_w = (flag_table(monitor, groups[k]) for k in ("other_object, wrong", "moved_object, wrong", "word, wrong"))
    changed = groups["other_object, wrong"] + groups["moved_object, wrong"] + groups["other_object, right"] + groups["moved_object, right"]
    t = flag_table(monitor, changed)
    is_wrong = np.array([bool(r["wrong_run"]) for r in changed])
    rng = np.random.default_rng(int(cfg.get("seed", 0)))
    cluster = np.array([f"{r['task_id']}:{r['instructed_object']}:{r['kind']}" for r in changed])
    ids = [np.nonzero(cluster == c)[0] for c in np.unique(cluster)]
    draws = {"probe": [], "typed": []}
    for _ in range(int(cfg["evaluation"]["bootstrap_draws"])):
        i = np.concatenate([ids[k] for k in rng.integers(0, len(ids), len(ids))])
        for k, key in (("probe", "probe_distance"), ("typed", "typed_distance")):
            v = auc(t[key][i], is_wrong[i])
            if v is not None:
                draws[k].append(v)
    interval = lambda k: [round(float(x), 2) for x in np.percentile(draws[k], [2.5, 97.5])]
    return {
        "check 2, probe flag with the corrected point (post hoc)": {
            "wrong other-object runs flagged": rate(wrong_o["probe_flag"].sum(), len(wrong_o["probe_flag"])),
            "wrong moved-object runs flagged": rate(wrong_m["probe_flag"].sum(), len(wrong_m["probe_flag"])),
            "wrong unknown-word runs flagged": rate(wrong_w["probe_flag"].sum(), len(wrong_w["probe_flag"])),
            "false alarms on normal runs": rate(ok["probe_flag"].sum(), len(ok["probe_flag"])),
            "false alarms on normal runs, job 13's first rule (instructed point)": rate(ok_raw["probe_flag"].sum(), len(ok_raw["probe_flag"]))},
        "typed-plan flag on the wrong unknown-word runs": rate(wrong_w["typed_flag"].sum(), len(wrong_w["typed_flag"])),
        "changed runs, wrong (286) against right (34), AUC of the distance to the corrected point at step 0": {
            "probe": {"auc": auc(t["probe_distance"], is_wrong), "interval_95": interval("probe")},
            "typed plan": {"auc": auc(t["typed_distance"], is_wrong), "interval_95": interval("typed")},
            "interval": "bootstrap over the 32 (scene, asked object) pairs"},
    }


def summary_md(m):
    L = ["# CPU evaluation of the destination gate", "",
         "Written by `python -m src.evaluate --config config/cpu.yaml --device cpu`. Every number is computed from the cache of job 13's saved runs.", "",
         "## Task performance (the robot, no gate)", "", "| suite | task check passed, all 20 layouts | reporting layouts |", "|---|---|---|"]
    f = lambda r: f"{r['count']} of {r['of']}"
    for s, v in m["task_performance"]["normal_runs_task_check_passed"].items():
        L.append(f"| {s} | {f(v['all_20_layouts'])} | {f(v['reporting_layouts'])} |")
    L += ["", "Changed runs that went wrong: " + ", ".join(f"{k} {f(v)}" for k, v in m["task_performance"]["changed_runs_went_wrong"].items()) + ".", "",
          "## Policy behavior (the gate)", "", "| kind of run | episodes | act | defer | hand_off | repair |", "|---|---|---|---|---|---|"]
    for k, v in m["policy"]["outcomes_by_kind_of_run"].items():
        L.append(f"| {k} | {v['episodes']} | {v['act']} | {v['defer']} | {v['hand_off']} | {v['repair']} |")
    L += ["", "False admissions:"] + [f"- {k}: {f(v)}" for k, v in m["policy"]["false_admissions"].items()]
    L += ["", "Unnecessary deferrals:"] + [f"- {k}: {f(v)}" for k, v in m["policy"]["unnecessary_deferrals"].items()]
    L += ["", "## Simpler gates on the same runs", "", "| gate | wrong-destination runs admitted | normal runs not admitted | changed runs that went right, not admitted |", "|---|---|---|---|"]
    for k, v in m["baselines"].items():
        L.append(f"| {k} | " + " | ".join(f(x) for x in v.values()) + " |")
    L += ["", "## Injected faults (on the normal runs that did their task)", "",
          f"With no fault, {f(m['failure_injection']['the same runs with no fault, not admitted'])} of these runs are not admitted.", "",
          "| fault | episodes | not admitted | act | defer | hand_off |", "|---|---|---|---|---|---|"]
    for k, v in m["failure_injection"]["faults"].items():
        L.append(f"| {k} | {v['episodes']} | {f(v['not_admitted'])} | {v['act']} | {v['defer']} | {v['hand_off']} |")
    L += ["", "## Repair", ""] + [f"- {k}: " + (json.dumps(v) if not isinstance(v, dict) else "; ".join(f"{a} {f(b) if isinstance(b, dict) else b}" for a, b in v.items()))
                                 for k, v in m["repair"].items()]
    sh = m["post_hoc_rule"]["split_half"]
    L += ["", "## The flag rule, chosen on half the runs", "", f"Chosen on even layouts: point = {sh['chosen']['point']}, circle share = {sh['chosen']['circle_share']}.",
          f"Scored on odd layouts: {json.dumps(sh['chosen_rule_scored_on_odd_layouts'])}", "",
          "## Runtime", "", f"{m['runtime']['wall_time_seconds']} s wall, peak memory {m['runtime']['peak_memory_mb']} MB, {m['runtime']['episodes']} episodes, CPU only.", ""]
    return "\n".join(L)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m src.evaluate")
    parser.add_argument("--config", required=True)
    parser.add_argument("--device", default="cpu")
    args = parser.parse_args(argv)
    start = time.perf_counter()
    from src.monitor import pipeline as P
    cfg = P.load_config(args.config, args.device)
    P.set_threads(cfg)
    from src.monitor.core import ROOT, used_normal
    from src.monitor.receipt import write_receipts
    monitor = P.build_monitor(cfg)
    decisions = P.run_all(monitor, cfg)
    trace_sha = P.write_trace(cfg["outputs"]["trace"], decisions, cfg, monitor)

    runs = monitor.cache["runs"]
    groups = {"normal, ok": [r for r in P.group_runs(monitor, "normal") if used_normal(r, monitor.cache)]}
    for g in ("other_object", "moved_object", "word"):
        groups[f"{g}, wrong"] = [r for r in runs if r["group"] == g and r["wrong_run"]]
        groups[f"{g}, right"] = [r for r in runs if r["group"] == g and not r["wrong_run"]]
    base, tables = baselines(monitor, groups)
    metrics = {
        "what": "ECE 532 final project, CPU evaluation of the destination gate on the saved runs of job 13 (VLA-0-Smol, LIBERO)",
        "config": cfg["_path"], "config_sha256": cfg["_sha256"], "cache_sha256": monitor.cache["sha256"], "trace_sha256": trace_sha,
        "episodes": {"saved runs": sum(not d["injection"] for d in decisions), "injected faults": sum(bool(d["injection"]) for d in decisions)},
        "task_performance": task_performance(monitor),
        "policy": policy_metrics(decisions),
        "baselines": base,
        "checker_coverage": coverage(decisions),
        "checker_agreement": agreement({"normal runs that did their task": tables["ok"], "wrong-destination runs": tables["wrong"],
                                        "changed runs that went right": tables["right"]}),
        "circle_calibration_and_check_1": calibration(monitor, groups["normal, ok"]),
        "failure_injection": {"the same runs with no fault, not admitted": untouched_admitted(decisions), "faults": injection_metrics(decisions)},
        "repair": repair_metrics(decisions, monitor),
        "post_hoc_rule": {"note": "the corrected instructed point was chosen after job 13's results were seen; every flag number that uses it is post hoc",
                          "split_half": split_half(monitor, groups, cfg)},
        "reproduces": reproduces(monitor, groups, cfg),
        "typed_plan_fit": monitor.typed_note,
    }
    seconds = time.perf_counter() - start
    row = P.record_compute(cfg["outputs"]["compute"], cfg["run_id"], cfg, monitor, seconds, {"episodes": len(decisions)})
    metrics["runtime"] = {"wall_time_seconds": row["wall_time_seconds"], "peak_memory_mb": row["peak_memory_mb"], "episodes": len(decisions),
                          "cpu_threads": row["cpu_threads"], "note": "timing differs from run to run; everything else in this file does not"}
    (ROOT / cfg["outputs"]["metrics"]).write_text(json.dumps(metrics, indent=1) + "\n")
    (ROOT / cfg["outputs"]["summary"]).write_text(summary_md(metrics))
    summary = {"episodes": len(decisions), "outcomes": P.count(decisions), "trace_sha256": trace_sha, "metrics": cfg["outputs"]["metrics"],
               "false_admissions": metrics["policy"]["false_admissions"], "unnecessary_deferrals": metrics["policy"]["unnecessary_deferrals"],
               "note": "the receipt lists the showcase episodes in full; every episode of the run is one line of the trace"}
    receipts = write_receipts(P.receipt_episodes(decisions, cfg, monitor), cfg, monitor, summary)
    print(summary_md(metrics))
    print(f"wrote {cfg['outputs']['metrics']}, {cfg['outputs']['summary']}, {', '.join(receipts)}, {cfg['outputs']['trace']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
