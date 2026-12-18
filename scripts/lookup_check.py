"""Lookup check (tried on Dec 18, after every result of job 13 and its checks was seen: post hoc).

Question: is the object the instruction names where its own task usually has it? Uses the instruction and the object's
position only. No activations, no typed plan.

  usual position   mean position of the task's named object over the task's normal runs on the building layouts (0-9)
  radius           per suite, the 90% quantile of the distance to the usual position on the choosing layouts (10-14)
  flag             the named object is farther from its usual position than the radius

Scored on the same runs as the "simpler gates" table of src/evaluate.py. CPU, about a second, from the cache.
Run:  python -m scripts.lookup_check --config config/cpu.yaml
"""
import argparse
import json
from pathlib import Path

import numpy as np

from src.evaluate import flag_table
from src.monitor import pipeline as P
from src.monitor.core import ROOT, used_normal

OUT = ROOT / "evidence/experiment_H/checks_after_job13/lookup"


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m scripts.lookup_check")
    parser.add_argument("--config", default="config/cpu.yaml")
    args = parser.parse_args(argv)
    cfg = P.load_config(args.config, "cpu")
    monitor = P.build_monitor(cfg)
    runs = monitor.cache["runs"]
    task = lambda r: monitor.sentence_task.get(r["sentence"], (r["instruction_suite"], int(r["instruction_task_id"])))

    # fit: usual position on the building layouts, radius on the choosing layouts (normal runs only)
    places = {}
    for r in monitor.normal:
        if int(r["layout"]) in monitor.build:
            places.setdefault(task(r), []).append(r["instructed_point"])
    usual = {k: np.mean(v, axis=0) for k, v in places.items()}
    distance = lambda r: float(np.linalg.norm(np.asarray(r["instructed_point"], np.float64) - usual[task(r)]))
    radius = {}
    for suite in sorted({r["suite"] for r in monitor.normal}):
        d = [distance(r) for r in monitor.normal if r["suite"] == suite and int(r["layout"]) in monitor.choose]
        radius[suite] = float(np.quantile(d, monitor.share))
    flag = lambda rs: np.array([distance(r) > radius[task(r)[0]] for r in rs])

    # score: the groups of src/evaluate.py
    wrong = [r for r in runs if r["group"] in ("other_object", "moved_object") and r["wrong_run"]]
    right = [r for r in runs if r["group"] in ("other_object", "moved_object") and not r["wrong_run"]]
    ok = [r for r in P.group_runs(monitor, "normal") if used_normal(r, monitor.cache)]
    look = {"wrong": flag(wrong), "right": flag(right), "ok": flag(ok)}
    both = {k: flag_table(monitor, v) for k, v in (("wrong", wrong), ("right", right), ("ok", ok))}
    rules = {"lookup only": lambda k: look[k],
             "probe flag only": lambda k: both[k]["probe_flag"],
             "typed-plan flag only": lambda k: both[k]["typed_flag"],
             "probe and typed plan (the gate)": lambda k: both[k]["probe_flag"] | both[k]["typed_flag"],
             "lookup and typed plan (no activations)": lambda k: look[k] | both[k]["typed_flag"]}
    table = {name: {"wrong runs let through": [int((~rule("wrong")).sum()), len(wrong)],
                    "normal runs stopped": [int(rule("ok").sum()), len(ok)],
                    "right runs stopped": [int(rule("right").sum()), len(right)]} for name, rule in rules.items()}
    cross = {"not in its usual place": {"went wrong": int(look["wrong"].sum()), "went right": int(look["right"].sum())},
             "in its usual place": {"went wrong": int((~look["wrong"]).sum()), "went right": int((~look["right"]).sum())}}
    result = {"note": "post hoc: tried on Dec 18 after every result of job 13 and its checks was seen",
              "radius_cm": {k: round(100 * v, 2) for k, v in radius.items()}, "changed_runs": cross, "gates": table,
              "suites_of_the_changed_runs": sorted({r["suite"] for r in wrong + right})}

    L = ["# Lookup check (post hoc: tried on Dec 18, after every result of job 13 and its checks was seen)", "",
         "Is the named object where its own task usually has it? Instruction and object position only.", "",
         "Radius (cm): " + ", ".join(f"{k} {v}" for k, v in result["radius_cm"].items()), "",
         f"Changed runs ({len(wrong) + len(right)}, all in {', '.join(result['suites_of_the_changed_runs'])}):", "",
         "| named object | robot went wrong | robot went right |", "|---|---|---|"]
    L += [f"| {k} | {v['went wrong']} | {v['went right']} |" for k, v in cross.items()]
    L += ["", "| gate | wrong runs let through | normal runs stopped | right runs stopped |", "|---|---|---|---|"]
    L += [f"| {n} | " + " | ".join(f"{a} of {b}" for a, b in t.values()) + " |" for n, t in table.items()]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(result, indent=1) + "\n")
    (OUT / "results.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
