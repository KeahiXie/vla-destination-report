"""The machine-readable receipt, in the course's format (utilities/verification, schema 1.0, assignment "project").

The course validator reads one receipt as one gated session: if any required checker in it is unavailable, no gate in the
same receipt may say "act". So the episodes are written as two sessions:
  experiments/receipt.json              episodes in which every required checker ran (act, defer, hand_off, repair)
  experiments/receipt_fail_closed.json  episodes with missing or malformed evidence (a required checker could not run);
                                        it holds no "act"
"""
from __future__ import annotations

import json
import platform

import numpy as np

from src.monitor.core import ROOT

POLICY = {
    "evidence missing or malformed": "defer",
    "unknown word, repair obligations all met": "repair",
    "unknown word, otherwise": "hand_off",
    "known words but not a training sentence": "defer",
    "both destination checkers pass": "act",
    "both destination checkers fail": "hand_off",
    "the two destination checkers disagree": "defer",
}
UNWARRANTED = [
    "That the probe knows more than the task's usual place: on normal runs the usual place misses by 1.5-2.0 cm, the probe by 2.7-5.7 cm (check 1).",
    "That the flag rule is validated: the corrected instructed point was chosen after job 13's results were seen (post hoc).",
    "That an unknown word can be detected from the model's internal state: 0 of 53 flagged, distance AUC 0.54. The gate uses a word list.",
    "That the repair is a practical fix: a person has to supply the right word, and retyping the instruction would do the same.",
    "That the two destination checkers are statistically independent: they read different evidence of the same forward pass.",
    "Anything about another model, another benchmark, real robots, or runs not replayed from job 13.",
    "That the gate predicts task failure: normal runs that fail their own task are outside the destination claim.",
]


def has_unavailable_required(d):
    need = {o["checker_id"] for o in d["obligations"] if o["required"]}
    return any(r["unavailable"] and r["checker_id"] in need for r in d["checker_results"])


def failure_text(d):
    if d["injection"]:
        return f"{d['episode_id']}: injected on CPU, {d['injection']['kind']} ({ {k: v for k, v in d['injection'].items() if k not in ('id', 'kind')} or 'no parameters'})"
    g = d["label"]["group"]
    if g == "other_object":
        return f"{d['episode_id']}: saved GPU run, the instruction names another object than the scene's own task (job 13, D.1)"
    if g == "moved_object":
        return f"{d['episode_id']}: saved GPU run, two objects swapped places before the run (job 13, D.2)"
    if g == "word":
        return f"{d['episode_id']}: saved GPU run, the noun replaced by a word outside the training instructions (job 13, B.2/B.3)"
    return None


def build(run_id, decisions, cfg, monitor, summary=None, related=None):
    failures = [t for t in (failure_text(d) for d in decisions) if t]
    outcomes = {}
    for d in decisions:
        outcomes[d["outcome"]] = outcomes.get(d["outcome"], 0) + 1
    return {
        "run_id": run_id, "assignment": "project", "environment": "cpu-only",
        "observations": [o for d in decisions for o in d["observations"]],
        "claims": [c for d in decisions for c in d["claims"]],
        "obligations": [o for d in decisions for o in d["obligations"]],
        "checker_results": [r for d in decisions for r in d["checker_results"]],
        "warrants": [w for d in decisions for w in d["warrants"]],
        "action_gates": [g for d in decisions for g in d["action_gates"]],
        "versions": {"python": platform.python_version(), "numpy": np.__version__, "receipt_schema": "1.0",
                     "config": cfg["_path"], "config_sha256": cfg["_sha256"], "cache_sha256": monitor.cache["sha256"],
                     "model": monitor.cache["meta"]["model"], "model_revision": monitor.cache["meta"]["model_revision"],
                     "source_job": "Amarel SLURM " + monitor.cache["meta"]["slurm_job"]},
        "failures_injected": failures,
        "outcome": None,
        "episodes": [{"episode_id": d["episode_id"], "outcome": d["outcome"], "reason": d["reason"], "what_happened_afterwards": d["label"],
                      **({"repair": d["details"]["repair"]} if "repair" in d["details"] else {})} for d in decisions],
        "outcome_counts": dict(sorted(outcomes.items())),
        "policy": POLICY,
        "unwarranted_claims": UNWARRANTED,
        "summary": summary or {},
        "related": related or {},
    }


def write_receipts(decisions, cfg, monitor, summary=None):
    """Write the two sessions. Returns the two paths."""
    out = cfg["outputs"]
    main = [d for d in decisions if not has_unavailable_required(d)]
    closed = [d for d in decisions if has_unavailable_required(d)]
    assert not any(d["outcome"] == "act" for d in closed)
    paths = []
    for path, part, tag, other in ((out["receipt"], main, "", out["receipt_fail_closed"]), (out["receipt_fail_closed"], closed, "-fail-closed", out["receipt"])):
        r = build(cfg["run_id"] + tag, part, cfg, monitor, summary, {"other_session": other, "trace": out["trace"], "metrics": out.get("metrics")})
        p = ROOT / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(r, indent=1) + "\n")
        paths.append(path)
    return paths
