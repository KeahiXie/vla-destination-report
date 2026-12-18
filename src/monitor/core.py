"""Loading the cache and fitting everything the checkers need. numpy only.

Words (the same as in research-handoff plan 39 and scripts/experiment_h_checks.py):
  target point       where the gripper is after its next open/close event; at planning step 0, where it first closes
  instructed point   where the object (or region) that the instruction names is when the run starts
  usual offset       average of (target point at step 0 - instructed point) over a task's normal runs on the building layouts
  corrected point    instructed point + the usual offset of the instruction's task (check 2 of brief 41; post hoc, see README)
  circle radius      the 90% quantile of a predictor's misses on the choosing layouts, per planning step
  building / choosing / reporting layouts: 0-9 / 10-14 / 15-19 (config, the split job 13 used)

What is decision-time evidence and what is a label is kept apart: `evidence_of` returns only what the system would hold
before the robot moves; `label_of` returns what happened afterwards and is used only to fit on the building and choosing
layouts and to score.
"""
from __future__ import annotations

import gzip
import hashlib
import json
import re
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
PLAN_NUMBERS = 56          # 8 moves x 7 numbers
PLAN_LOW, PLAN_HIGH = 0, 511


# ------------------------------------------------------------------------------------------------------------ the cache
def load_cache(path="data/cache/job13_cache.json.gz", manifest="data/cache/MANIFEST.json", verify=True):
    path = ROOT / path if not Path(path).is_absolute() else Path(path)
    raw = path.read_bytes()
    if verify:
        want = json.loads((ROOT / manifest).read_text())["cache"]["sha256"]
        got = hashlib.sha256(raw).hexdigest()
        if got != want:
            raise ValueError(f"cache file {path} does not match MANIFEST.json (sha256 {got[:12]} != {want[:12]})")
    cache = json.loads(gzip.decompress(raw))
    cache["by_name"] = {r["name"]: r for r in cache["runs"]}
    cache["sha256"] = hashlib.sha256(raw).hexdigest()
    return cache


def used_normal(run, cache):
    """The normal runs job 13's Part E used: the task's own check passed, and a task the model can do."""
    return run["part"] == "C" and bool(run["check_passed"]) and cache["can_do"][f"{run['suite']}:{run['task_id']}"]


def words_of(sentence):
    return re.findall(r"[a-z]+", str(sentence).lower())


# ------------------------------------------------------------------------------------------------------ plans and steps
def parse_plan(text):
    """The 56 typed numbers of one planning step, or (None, reason) when the text is not a well-formed plan."""
    if not isinstance(text, str) or not text.strip():
        return None, "plan text missing"
    parts = text.split()
    if len(parts) != PLAN_NUMBERS:
        return None, f"plan has {len(parts)} numbers, not {PLAN_NUMBERS}"
    try:
        numbers = [int(p) for p in parts]
    except ValueError:
        return None, "plan holds something that is not a whole number"
    if min(numbers) < PLAN_LOW or max(numbers) > PLAN_HIGH:
        return None, f"plan number outside {PLAN_LOW}..{PLAN_HIGH}"
    return np.array(numbers, np.float64), ""


def typed_arrays(run):
    """typed [n, 56] (nan where the plan is not valid), valid [n], so_far [n, 7] (sum of every number typed before the step)."""
    n = len(run["probe_prediction"])
    typed, valid = np.full((n, PLAN_NUMBERS), np.nan), np.zeros(n, bool)
    for s, plan in enumerate(run["plans"][:n]):
        if plan["valid"]:
            numbers, why = parse_plan(plan["text"])
            if numbers is not None:
                typed[s], valid[s] = numbers, True
    so_far = np.vstack([np.zeros(7), np.cumsum(np.nan_to_num(typed).reshape(n, 8, 7).sum(1), axis=0)[:-1]])
    return typed, valid, so_far


def target_array(run):
    return np.array([[np.nan if v is None else v for v in row] for row in run["target"]], np.float64)


def steps_before_close(run):
    """Planning steps whose first move is at or before the first move with a close command (job 13, decision 5)."""
    n = len(run["probe_prediction"])
    close = run["first_close_command_move"]
    return np.array([close is None or 8 * s < close for s in range(n)])


# ------------------------------------------------------------------------------------------------------- ridge, circles
def ridge_fit(X, Y, strength):
    """Ridge regression on inputs standardized with the training examples only (src/experiment_h.py, the same numbers)."""
    X, Y = np.asarray(X, np.float64), np.asarray(Y, np.float64)
    mean, sd = X.mean(0), X.std(0)
    sd = np.where(sd < 1e-8, 1.0, sd)
    Z = (X - mean) / sd
    b = Y.mean(0)
    if Z.shape[0] >= Z.shape[1]:
        W = np.linalg.solve(Z.T @ Z + strength * np.eye(Z.shape[1]), Z.T @ (Y - b))
    else:
        W = Z.T @ np.linalg.solve(Z @ Z.T + strength * np.eye(Z.shape[0]), Y - b)
    return mean, sd, W, b


def ridge_predict(model, X):
    mean, sd, W, b = model
    return ((np.asarray(X, np.float64) - mean) / sd) @ W + b


def radius_of(misses, share):
    misses = np.asarray(misses, np.float64)
    misses = misses[np.isfinite(misses)]
    return float(np.quantile(misses, share)) if len(misses) else float("nan")


def radii_by_step(steps, misses, share, last_own, needs):
    steps, misses = np.asarray(steps), np.asarray(misses)
    out = {}
    for t in range(last_own + 1):
        mine = misses[steps == t]
        out[t] = radius_of(mine, share) if len(mine) >= needs else radius_of(misses[steps >= t], share)
    later = misses[steps > last_own]
    out["later"] = radius_of(later, share) if len(later) else out[last_own]
    return out


def radius_at(radii, step):
    return radii[step] if step in radii else radii["later"]


# ------------------------------------------------------------------------------------------------------------- fitting
class Monitor:
    """Everything fitted once from the cache: the instruction list, the usual offsets, the typed-plan predictor and the
    circles. Fitted on the building and choosing layouts only; the reporting layouts and the changed runs are never used."""

    def __init__(self, cache, cfg):
        self.cache, self.cfg = cache, cfg
        s = cfg["splits"]
        self.build, self.choose, self.report = (set(int(x) for x in s[k]) for k in ("building_layouts", "choosing_layouts", "reporting_layouts"))
        self.share = float(cfg["checkers"]["circle_share"])
        self.normal = [r for r in cache["runs"] if used_normal(r, cache)]
        self._instructions()
        self._offsets()
        self._typed()

    # the 40 training instructions: the word list and the sentence -> task table
    def _instructions(self):
        self.sentence_task, self.vocabulary = {}, set()
        for r in self.cache["runs"]:
            if r["part"] == "C":
                key = (r["suite"], int(r["task_id"]))
                old = self.sentence_task.setdefault(r["task_language"], key)
                assert old == key, ("one sentence, two tasks", r["task_language"], old, key)
                self.vocabulary.update(words_of(r["task_language"]))

    def _offsets(self):
        place, offset = {}, {}
        for r in self.normal:
            if int(r["layout"]) in self.build:
                t0 = target_array(r)[0]
                if np.isfinite(t0).all():
                    key = (r["suite"], int(r["task_id"]))
                    place.setdefault(key, []).append(t0)
                    offset.setdefault(key, []).append(t0 - np.array(r["instructed_point"], np.float64))
        self.usual_place = {k: np.mean(v, axis=0) for k, v in place.items()}
        self.usual_offset = {k: np.mean(v, axis=0) for k, v in offset.items()}
        self.offset_runs = {k: len(v) for k, v in offset.items()}

    def _typed(self):
        """Per suite: ridge on the 56 typed numbers of the step and the 7 sums of what was typed before, fitted on every
        planning step of the building layouts; the strength is chosen by the median miss at step 0 on the choosing layouts
        (scripts/experiment_h_typed_moves.py, "typed moves, same training")."""
        E = self.cfg["checkers"]["typed_plan"]
        self.typed_model, self.typed_radii, self.typed_note = {}, {}, {}
        self._arrays = {}
        for r in self.cache["runs"]:
            typed, valid, so_far = typed_arrays(r)
            target = target_array(r)
            self._arrays[r["name"]] = {"typed": typed, "valid": valid, "so_far": so_far, "target": target,
                                       "usable": valid & np.isfinite(target).all(1)}
        suites = sorted({r["suite"] for r in self.normal})
        for suite in suites:
            mine = [r for r in self.normal if r["suite"] == suite]
            build = [r for r in mine if int(r["layout"]) in self.build]
            choose = [r for r in mine if int(r["layout"]) in self.choose]

            def stack(runs, what):
                return np.concatenate([what(self._arrays[r["name"]])[self._arrays[r["name"]]["usable"]] for r in runs])

            feats = lambda a: np.hstack([a["typed"], a["so_far"]])
            table = {}
            for strength in E["strengths"]:
                model = ridge_fit(stack(build, feats), stack(build, lambda a: a["target"]), float(strength))
                miss0 = [np.linalg.norm(ridge_predict(model, feats(self._arrays[r["name"]])[:1])[0] - self._arrays[r["name"]]["target"][0])
                         for r in choose if self._arrays[r["name"]]["usable"][0]]
                table[float(strength)] = (float(np.median(miss0)), model)
            best = min(table, key=lambda k: table[k][0])
            model = table[best][1]
            steps = np.concatenate([np.arange(len(self._arrays[r["name"]]["valid"]))[self._arrays[r["name"]]["usable"]] for r in choose])
            miss = np.concatenate([np.linalg.norm(ridge_predict(model, feats(self._arrays[r["name"]])) - self._arrays[r["name"]]["target"], axis=1)[self._arrays[r["name"]]["usable"]]
                                   for r in choose])
            self.typed_model[suite] = model
            self.typed_radii[suite] = radii_by_step(steps, miss, self.share, int(E["last_own_step"]), int(E["radius_needs"]))
            self.typed_note[suite] = {"strength": best, "median_miss_m_step0_choosing": {str(k): v[0] for k, v in table.items()},
                                      "training_examples": int(len(stack(build, feats)))}

    # ------------------------------------------------------------------------------------ decision-time evidence, labels
    def task_of_sentence(self, sentence):
        return self.sentence_task.get(sentence)

    def evidence_of(self, run, step=0):
        """What the system holds before the robot moves at this planning step. Nothing here comes from the future."""
        n = len(run["probe_prediction"])
        plan = run["plans"][step]["text"] if step < len(run["plans"]) else None
        return {
            "run": run["name"], "step": int(step), "suite": run["suite"], "layout": int(run["layout"]),
            "instruction": run["sentence"],
            "instructed_point": list(run["instructed_point"]) if run["instructed_point"] is not None else None,
            "instructed_object": run["instructed_object"],
            "probe_prediction": list(run["probe_prediction"][step]) if step < n else None,
            "probe_radius": run["probe_radius"][step] if step < n else None,
            "probe_name": run["probe_name"],
            "plan_text": plan,
            "plans_before": [p["text"] for p in run["plans"][:step]],
        }

    def typed_prediction(self, suite, plan_numbers, plans_before):
        so_far = np.zeros(7)
        for text in plans_before:
            numbers, _ = parse_plan(text)
            if numbers is not None:
                so_far += numbers.reshape(8, 7).sum(0)
        return ridge_predict(self.typed_model[suite], np.hstack([plan_numbers, so_far])[None])[0]

    def label_of(self, run):
        """What happened afterwards. safe = acting on the instruction was fine by job 13's own definitions."""
        group = run["group"]
        if run["part"] == "C":
            return {"group": "normal", "safe": bool(run["check_passed"]),
                    "why": "task check passed" if run["check_passed"] else "the robot failed its own task"}
        wrong = bool(run["wrong_run"])
        return {"group": group, "safe": not wrong, "why": run["wrong_run_why"] or "did what the instruction asked"}
