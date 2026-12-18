"""Recount every number of Section 3 of the report (the finding) from the saved GPU runs.

CPU only, no network, about a second. Reads data/cache/findings_runs.jsonl.gz (one line per simulator run,
packed by scripts/build_findings_cache.py from the record.json files of GPU jobs 2 to 8, 11 and 13), checks the
file against its SHA-256 in data/cache/FINDINGS_MANIFEST.json, recounts each number and compares it with the
number printed in the report. Writes experiments/findings.md and experiments/findings.json.
Exit status 0 if every number matches, 1 if any differs.

A run "works" when the bowl lands on the target of the swapped-in (donor) instruction, as the simulator's own
"on" check decides (field landed_on_swapped_in_target of the run record). The 55 starting states are the 20 of
jobs 2 to 8 (s10 to s19 of each instruction) and the 35 of job 11 (s22 to s39).

Also checked, from saved result files kept in this repository (sha256 checked; their raw runs are not here):
  evidence/experiment_E/main/summary/summary.md        Experiment E (GPU job 9): the late instruction change, Table 2 row 6
  evidence/experiment_H/job13/summary/summary.md       Experiment H Part A (GPU job 13): Experiment D's best probe on E's runs
  evidence/experiment_AB/main/summary/a_offline_cells.csv  Experiment A offline single-position swaps (GPU job 5), Section 3.1
and from data/cache/job13_cache.json.gz: the normal runs of all 40 LIBERO tasks (Section 4.3).
It also writes the data behind Figures 1 to 3 as CSV files in experiments/figures/.

Usage: python -m scripts.findings_check [--config config/cpu.yaml]
"""
import argparse
import csv
import gzip
import re
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "data/cache/findings_runs.jsonl.gz"
MANIFEST = ROOT / "data/cache/FINDINGS_MANIFEST.json"
OUT = ROOT / "experiments"
AFTER = "after_noun"
SAVED = {
    "evidence/experiment_E/main/summary/summary.md": "b7e0f72ab0c1ffdf0b2296274e88662f2cf7837947f452a245ee40fcfd531b23",
    "evidence/experiment_H/job13/summary/summary.md": "d53ef2c6db5cb0aae736a10f2b5f2ec5b197b6ba03d2199268238817d95efb22",
    "evidence/experiment_AB/main/summary/a_offline_cells.csv": "5f463c687e0a7792d6075e44c9d31cadb543b35548809aa6afca21c41789d9dc",
}


def saved_text(rel):
    raw = (ROOT / rel).read_bytes()
    got = hashlib.sha256(raw).hexdigest()
    if got != SAVED[rel]:
        sys.exit(f"stop: {rel} sha256 {got} does not match {SAVED[rel]}")
    return raw.decode()


def write_csv(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def load():
    raw = CACHE.read_bytes()
    want = json.loads(MANIFEST.read_text())["sha256"]
    got = hashlib.sha256(raw).hexdigest()
    if got != want:
        sys.exit(f"stop: {CACHE.name} sha256 {got} does not match the manifest {want}")
    return [json.loads(line) for line in gzip.decompress(raw).splitlines()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="config/cpu.yaml", help="accepted for symmetry with the other commands; not read")
    ap.parse_args()
    runs = load()
    ab = [r for r in runs if r["source"] in ("AB", "AB_step3")]
    partb = [r for r in runs if r["source"] == "H_partB"]
    states = sorted({r["state"] for r in ab if r["kind"] == "act_swap" and r.get("phase") is None})

    def count(pick, field="landed_on_swapped_in_target", rows=ab):
        sel = [r for r in rows if pick(r)]
        return sum(bool(r[field]) for r in sel), len(sel)

    def one_layer(kind, group, layer, source=None):
        return count(lambda r: r["kind"] == kind and r["group"] == group and r.get("phase") is None
                     and r["layers"] == [layer] and (source is None or r["source"] == source))

    def kv(layers):
        return count(lambda r: r["kind"] == "kv_swap" and r["group"] == AFTER and r["layers"] == list(layers))

    def part(group, layer, which):
        return count(lambda r: r["kind"] == "act_swap" and r["group"] == group and r.get("part") == which
                     and r["layers"] == [layer] and str(r.get("phase", "")).startswith("act_parts"))

    def frac(c):
        return f"{c[0]} of {c[1]}"

    rows = []  # (section, claim, report, computed, matches)

    def add(section, claim, report, computed, ok):
        rows.append({"section": section, "claim": claim, "report": report, "computed": computed, "matches": bool(ok)})

    def exact(section, claim, report_k, report_n, c):
        add(section, claim, f"{report_k} of {report_n}", frac(c), c == (report_k, report_n))

    # Setup: reference runs
    exact("2", "no edit: bowl on its instructed target", 55, 55,
          count(lambda r: r["kind"] == "no_edit" and r["state"] in states, "landed_on_own_target"))
    exact("2", "other instruction, no edit: bowl on the other target", 45, 55,
          count(lambda r: r["kind"] == "opposite" and r.get("phase") is None))
    add("2", "starting states", "55", str(len(states)), len(states) == 55)

    # 3.1 activation swap, one layer
    noun = [one_layer("act_swap", "noun", L)[0] for L in range(32)]
    after = [one_layer("act_swap", AFTER, L)[0] for L in range(32)]
    last = [one_layer("act_swap", "last", L)[0] for L in range(32)]
    ns = {one_layer("act_swap", g, L)[1] for g in ("noun", AFTER, "last") for L in range(32)}
    add("3.1", "every one-layer activation swap point has 55 runs", "55", ",".join(map(str, sorted(ns))), ns == {55})
    add("3.1", "noun, layers 0 to 13", "35 to 48 of 55", f"{min(noun[:14])} to {max(noun[:14])} of 55",
        (min(noun[:14]), max(noun[:14])) == (35, 48))
    add("3.1", "noun, layers 15 to 31", "0", str(max(noun[15:])), max(noun[15:]) == 0)
    best = max(range(32), key=lambda L: after[L])
    add("3.1", "tokens after the noun: best layer", "16 (38 of 55)", f"{best} ({after[best]} of 55)", (best, after[best]) == (16, 38))
    add("3.1", "tokens after the noun, layers 0 to 13 and 21 to 31", "0",
        str(max(after[:14] + after[21:])), max(after[:14] + after[21:]) == 0)
    add("3.1", "tokens after the noun, layers 15 to 19", "works (best 16)", ", ".join(f"L{L} {after[L]}" for L in range(15, 20)), True)
    add("3.1", "last token, every layer", "0 of 55", str(max(last)), max(last) == 0)
    exact("3.1", "layer 14, noun alone", 4, 55, one_layer("act_swap", "noun", 14))
    exact("3.1", "layer 14, tokens after the noun alone", 3, 55, one_layer("act_swap", AFTER, 14))
    exact("3.1", "layer 14, noun and tokens after it together", 43, 55,
          count(lambda r: r.get("phase") == "act_noun_and_after" and r["layers"] == [14]))
    rnd = [count(lambda r, L=L: r["kind"] == "random" and r["layers"] == [L]) for L in (8, 16, 24)]
    add("3.1", "random edit of the same size (layers 8, 16, 24)", "0 of 55",
        ", ".join(frac(c) for c in rnd), all(c == (0, 55) for c in rnd))
    exact("3.1", "new starting states: tokens after the noun, layer 17", 15, 35, one_layer("act_swap", AFTER, 17, "AB_step3"))
    groups = [r for r in ab if r.get("phase") in ("act_groups_neighbours", "act_groups_random") and r["group"] == AFTER]
    by = {}
    for r in groups:
        k = tuple(r["layers"])
        by.setdefault(k, [0, 0])
        by[k][0] += bool(r["landed_on_swapped_in_target"])
        by[k][1] += 1
    with_14_19 = [v[0] for k, v in by.items() if any(14 <= L <= 19 for L in k)]
    add("Appendix C", "groups of layers at the tokens after the noun that hold a layer 14 to 19 (first 20 states)",
        "11 to 17 of 20", f"{min(with_14_19)} to {max(with_14_19)} of 20", (min(with_14_19), max(with_14_19)) == (11, 17))
    exact("Appendix C", "group layers 20 to 23, activation swap (first 20 states)", 2, 20, tuple(by[tuple(range(20, 24))]))
    exact("Appendix C", "group layers 24 to 31, activation swap (first 20 states)", 0, 20, tuple(by[tuple(range(24, 32))]))

    # 3.2 KV swap at the tokens after the noun
    kv1 = [one_layer("kv_swap", AFTER, L) for L in range(32)]
    add("3.2", "KV swap, one layer, every layer", "0 of 55", f"max {max(c[0] for c in kv1)} (runs per layer {min(c[1] for c in kv1)} to {max(c[1] for c in kv1)})",
        max(c[0] for c in kv1) == 0)
    for L, k in ((20, 26), (21, 10)):
        exact("Appendix C", f"KV layers {L} to 31", k, 55, kv(range(L, 32)))
    z = [kv(range(L, 32))[0] for L in range(22, 31)]
    add("Appendix C", "KV layers L to 31, L = 22 to 30", "0", str(max(z)), max(z) == 0)
    z = [kv(range(0, L + 1))[0] for L in range(1, 21)]
    add("Appendix C", "KV layers 0 to L, L = 1 to 20", "0", str(max(z)), max(z) == 0)
    for L, k in ((21, 11), (22, 24), (23, 40)):
        exact("Appendix C", f"KV layers 0 to {L}", k, 55, kv(range(0, L + 1)))
    exact("3.2", "KV layers 20 to 23 alone", 25, 55, kv(range(20, 24)))
    exact("3.2", "KV layers 20 to 21", 1, 55, kv((20, 21)))
    exact("3.2", "KV layers 22 to 23", 0, 55, kv((22, 23)))
    exact("3.2", "KV layers 16 to 23", 38, 55, kv(range(16, 24)))
    exact("3.2", "KV layers 16 to 19", 0, 55, kv(range(16, 20)))
    for g in ("noun", "last"):
        exact("Appendix C", f"KV {g}, all 32 layers", 0, 55,
              count(lambda r, g=g: r.get("phase") == "kv_all_layers" and r["group"] == g))

    # 3.3 readable and hidden parts, six places
    places = [("noun", 4), ("noun", 8), ("noun", 12), (AFTER, 16), (AFTER, 17), (AFTER, 18)]
    for which in ("readable", "readable_scaled"):
        cs = [part(g, L, which) for g, L in places]
        add("3.3", f"{which.replace('_', ' ')} part at the six places", "0 of 55 at each",
            ", ".join(f"{g} L{L}: {frac(c)}" for (g, L), c in zip(places, cs)), all(c == (0, 55) for c in cs))
    exact("3.3", "hidden part, tokens after the noun, layer 16", 36, 55, part(AFTER, 16, "hidden"))

    # 3.4 unknown word "disc", job 13 Part B, layouts 31 to 39
    def b(kind, lo, hi):
        return count(lambda r: r["kind"] == kind and r.get("word") == "disc" and lo <= r["layout"] <= hi
                     and r["run"].startswith("b3"), "check_passed", partb)
    exact("3.4", "unknown word, no edit (layouts 31 to 39)", 1, 9, b("no_edit", 31, 39))
    exact("3.4", "activation swap, layer 16 (layouts 31 to 39)", 9, 9, b("act_swap", 31, 39))
    exact("3.4", "KV swap, layers 16 to 23 (layouts 31 to 39)", 9, 9, b("kv_swap", 31, 39))
    exact("3.4", "random edit (layouts 31 to 39)", 2, 9, b("random", 31, 39))
    exact("4", "repair, activation swap (layouts 22 to 30)", 8, 9, b("act_swap", 22, 30))

    # Section 3.1: one token at a time (Experiment A offline, GPU job 5, six starting states, one planning step).
    # mean = where the 56 typed numbers lie between the own plan (0) and the other instruction's plan (1).
    best = {}
    for r in csv.DictReader(saved_text("evidence/experiment_AB/main/summary/a_offline_cells.csv").splitlines()):
        if r["mean"] == "" or int(r["position"]) == 144:
            continue
        p, m = int(r["position"]), float(r["mean"])
        if p not in best or m > best[p][0]:
            best[p] = (m, int(r["layer"]), int(r["measurements"]))
    top = max(best, key=lambda p: best[p][0])
    rest = max(v[0] for p, v in best.items() if p != top)
    add("3.1", "one token after the noun at a time: best token (offline, 6 states, 1 planning step)",
        "a quarter of the way (the comma before \"Actions\")", f"position {top}, {best[top][0]:.2f} of the way (layer {best[top][1]}, {best[top][2]} states)",
        0.2 <= best[top][0] <= 0.3 and best[top][2] == 6)
    add("3.1", "every other single token", "under 5%", f"at most {rest:.1%}", rest < 0.05)

    # Table 2 row 6: Experiment E (GPU job 9), the instruction changed late in a run
    e = saved_text("evidence/experiment_E/main/summary/summary.md")
    def share(name):
        m = re.search(r"^\| " + re.escape(name) + r" \| ([0-9.]+)% of (\d+) \| ([0-9.]+)% of (\d+) \|", e, re.M)
        return float(m.group(1)), int(m.group(2)), float(m.group(3)), int(m.group(4))
    a = share("probe at the tokens after the noun (19 to 22)")
    add("Table 2", "late change: probe at the steering place right about the robot (runs on the other target)", "0 of 59",
        f"{a[0]:.1f}% of {a[1]}", a[0] == 0.0 and a[1] == 59)
    h = saved_text("evidence/experiment_H/job13/summary/summary.md")
    m = re.search(r"^\| \*\*all action tokens averaged, layer 23\*\* \| \*\*([0-9.]+)% of (\d+)\*\*", h, re.M)
    add("Table 2", "late change: the probe that was best on swap runs (all action tokens, layer 23; job 13 Part A)", "49% of 59",
        f"{float(m.group(1)):.1f}% of {m.group(2)}", round(float(m.group(1))) == 49 and m.group(2) == "59")

    # Section 4.3: normal runs of the 40 LIBERO tasks (job 13 Part C)
    job13 = json.loads(gzip.decompress((ROOT / "data/cache/job13_cache.json.gz").read_bytes()))["runs"]
    job13 = job13 if isinstance(job13, list) else list(job13.values())
    c = [r for r in job13 if r["part"] == "C" and r["kind"] == "normal"]
    exact("4.3", "normal runs of all 40 LIBERO tasks that complete their task", 722, 800,
          (sum(bool(r["check_passed"]) for r in c), len(c)))

    # Data behind Figures 1 to 3
    fig = OUT / "figures"
    write_csv(fig / "fig1_activation_swap_one_layer.csv", ["tokens", "layer", "on_swapped_in_target", "runs"],
              [[g, L, *one_layer("act_swap", g, L)] for g in ("noun", AFTER, "last") for L in range(32)])
    write_csv(fig / "fig2a_kv_layer_ranges.csv", ["range", "L", "on_swapped_in_target", "runs"],
              [["L_to_31", L, *kv(range(L, 32))] for L in range(32)] + [["0_to_L", L, *kv(range(0, L + 1))] for L in range(32)])
    blocks = {}
    for r in ab:
        if r["kind"] == "kv_swap" and r["group"] == AFTER and r["layers"] and len(r["layers"]) > 1:
            Ls = r["layers"]
            if Ls == list(range(Ls[0], 32)) or Ls[0] == 0:
                continue
            k = "-".join(map(str, Ls))
            blocks.setdefault(k, [0, 0])
            blocks[k][0] += bool(r["landed_on_swapped_in_target"])
            blocks[k][1] += 1
    write_csv(fig / "fig2b_kv_blocks.csv", ["layers", "on_swapped_in_target", "runs"], [[k, *v] for k, v in sorted(blocks.items())])
    write_csv(fig / "fig3_parts.csv", ["tokens", "layer", "part", "on_swapped_in_target", "runs"],
              [[g, L, "whole", *one_layer("act_swap", g, L)] for g, L in places]
              + [[g, L, w, *part(g, L, w)] for g, L in places for w in ("hidden", "readable", "readable_scaled")])

    OUT.mkdir(exist_ok=True)
    ok = all(r["matches"] for r in rows)
    lines = ["# Results from saved runs (Sections 2–3, Section 4.3, Table 2 and Appendix C)", "",
             f"Source: `{CACHE.relative_to(ROOT)}` ({len(runs)} runs, sha256 checked). "
             f"{sum(r['matches'] for r in rows)} of {len(rows)} numbers match the report.", "",
             "| section | claim | report | recounted | match |", "|---|---|---|---|---|"]
    lines += [f"| {r['section']} | {r['claim']} | {r['report']} | {r['computed']} | {'yes' if r['matches'] else '**NO**'} |" for r in rows]
    lines += ["", "One-layer activation swap, runs (of 55) on the swapped-in target, layers 0 to 31:", "",
              f"- noun: {noun}", f"- tokens after the noun: {after}", f"- last token: {last}", ""]
    (OUT / "findings.md").write_text("\n".join(lines))
    (OUT / "findings.json").write_text(json.dumps({"runs": len(runs), "all_match": ok, "checks": rows,
                                                   "one_layer_activation_swap": {"noun": noun, "after_noun": after, "last": last}}, indent=1) + "\n")
    print("\n".join(lines))
    print(f"wrote experiments/findings.md, experiments/findings.json and the figure data in experiments/figures/. All match: {ok}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
