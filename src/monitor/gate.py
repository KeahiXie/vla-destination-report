"""Claims, obligations, checkers, the fail-closed gate and the act / defer / hand off / repair policy.

The vocabulary (observation -> claim -> obligation -> checker -> warrant -> action gate -> receipt) and the dataclasses are
the course's own (utilities/verification/schema.py, copied unchanged from the A1 starter kit).

One episode = one planning step of one saved run, plus an optional injected fault. The steps, in order:

  0  input contract (protocol checker): is every piece of evidence there and well formed?
  1  claim "instruction_known" (protocol, medium risk): every word of the instruction is in the 40 training instructions.
     Checker: the word list (deterministic). It reads the instruction text only.
  2  claim "destination" (geometric, high risk): the next grasp will be at the object the instruction names.
     It is only raised when the instruction is one of the training sentences, because the instructed object and its
     usual offset come from that sentence. Its required obligations are the input contract, the word list, and two
     destination checkers:
       probe_flag       (statistical) the position probe's prediction, read from the internal activations, lies inside its
                        90% circle around the corrected instructed point
       typed_plan_flag  (statistical) the point predicted from the 56 numbers the model typed lies inside its own 90% circle
     The two read different evidence: activations before the plan is typed, and the output tokens. Neither reads the other.
  3  claim "repair" (interventional, critical risk), only raised when step 1 fails and a person supplied a replacement
     word: patching the replacement word's pass into the run takes the bowl to the plate. Three checkers, all required:
       repair_word_supplied   (human review, made operational: a named person put the word pair in the config)
       repair_evidence        (deterministic) a saved patched run for this word, this layout and this edit exists
       self_patch_identity    (deterministic, the invariant) patching a run with its own activation changes nothing, and a
                              zero patch does change the output (the saved Stage 0 numbers and check B.4 of job 13)

Policy (fail closed: anything not listed as "act" is not an action):
  evidence missing or malformed                         -> defer
  unknown word, repair claim's obligations all met      -> repair
  unknown word, otherwise                               -> hand_off
  known words but not a training sentence               -> defer   (the destination claim cannot be raised)
  both destination checkers pass                        -> act
  both fail                                             -> hand_off
  they disagree                                         -> defer
"""
from __future__ import annotations

from dataclasses import asdict

import numpy as np

from utilities.verification.schema import (ActionGate, ActionOutcome, BoundedWarrant, CheckerKind, CheckerResult, Observation,
                                           RiskTier, TypedClaim, VerificationObligation, evaluate_gate)

from src.monitor.core import PLAN_HIGH, PLAN_LOW, PLAN_NUMBERS, parse_plan, radius_at, words_of

CACHE_REF = "data/cache/job13_cache.json.gz"


def _finite_vector(v, n=3):
    try:
        a = np.asarray(v, np.float64)
    except (TypeError, ValueError):
        return False
    return a.shape == (n,) and bool(np.isfinite(a).all())


def _plain(obj):
    """Dataclass -> dict with enum values as strings."""
    d = asdict(obj)
    return {k: (v.value if hasattr(v, "value") else v) for k, v in d.items()}


# ---------------------------------------------------------------------------------------------------------- the checkers
def check_input_contract(eid, ev):
    """Protocol checker: every piece of evidence is present and well formed. Returns the result and what is usable."""
    problems, ok = [], {}
    ok["instruction"] = isinstance(ev.get("instruction"), str) and bool(ev["instruction"].strip())
    if not ok["instruction"]:
        problems.append("instruction text missing")
    ok["scene"] = _finite_vector(ev.get("instructed_point"))
    if not ok["scene"]:
        problems.append("instructed point missing or not finite")
    radius = ev.get("probe_radius")
    ok["probe"] = _finite_vector(ev.get("probe_prediction")) and isinstance(radius, (int, float)) and bool(np.isfinite(radius)) and radius > 0
    if not ok["probe"]:
        problems.append("probe prediction or its circle radius missing or not finite")
    numbers, why = parse_plan(ev.get("plan_text"))
    ok["plan"] = numbers is not None
    if not ok["plan"]:
        problems.append(f"typed plan not usable: {why}")
    for i, text in enumerate(ev.get("plans_before") or []):
        if parse_plan(text)[0] is None:
            ok["plan"] = False
            problems.append(f"an earlier typed plan (step {i}) is not usable")
            break
    result = CheckerResult(
        checker_id=f"{eid}/input_contract", checker_kind=CheckerKind.PROTOCOL, passed=not problems,
        message="all four evidence sources present and well formed" if not problems else "; ".join(problems),
        scope="presence and form of the evidence only; says nothing about whether the evidence is right",
        input_contract={"instruction": "non-empty text", "instructed_point": "3 finite numbers (metres)",
                        "probe_prediction": "3 finite numbers, radius > 0",
                        "plan_text": f"{PLAN_NUMBERS} whole numbers in {PLAN_LOW}..{PLAN_HIGH}"})
    return result, ok, numbers


def check_vocabulary(eid, ev, monitor, available):
    cid = f"{eid}/vocabulary"
    scope = "the instruction text against the word list of the 40 training instructions; not the model's internal state"
    contract = {"instruction": "text", "word_list": f"{len(monitor.vocabulary)} words of the 40 LIBERO instructions"}
    if not available:
        return CheckerResult(cid, CheckerKind.DETERMINISTIC, False, "instruction text unavailable", scope, contract, unavailable=True), []
    unknown = [w for w in words_of(ev["instruction"]) if w not in monitor.vocabulary]
    msg = "every word is in the training instructions" if not unknown else f"word(s) never seen in a training instruction: {', '.join(unknown)}"
    return CheckerResult(cid, CheckerKind.DETERMINISTIC, not unknown, msg, scope, contract), unknown


def check_probe_flag(eid, ev, corrected, available):
    cid = f"{eid}/probe_flag"
    scope = ("position probe (ridge on saved activations, " + str(ev.get("probe_name")) + ") at this planning step; fitted on normal runs "
             "of layouts 0-9, circle from layouts 10-14")
    contract = {"probe_prediction": "3 numbers (m)", "corrected_point": "3 numbers (m)", "radius": "90% circle (m)"}
    if not available or corrected is None:
        return CheckerResult(cid, CheckerKind.STATISTICAL, False, "probe reading or corrected point unavailable", scope, contract, unavailable=True), None
    d = float(np.linalg.norm(np.asarray(ev["probe_prediction"], np.float64) - corrected))
    r = float(ev["probe_radius"])
    ok = d <= r
    return CheckerResult(cid, CheckerKind.STATISTICAL, ok, f"probe points {100 * d:.1f} cm from the corrected instructed point; circle radius {100 * r:.1f} cm"
                         + ("" if ok else " -> flag"), scope, contract), {"distance_m": d, "radius_m": r}


def check_typed_plan_flag(eid, ev, monitor, corrected, numbers, available):
    cid = f"{eid}/typed_plan_flag"
    scope = ("ridge on the 56 numbers the model typed at this step and the sums typed before; uses output tokens only, no "
             "activations; fitted on normal runs of layouts 0-9, circle from layouts 10-14")
    contract = {"plan_text": f"{PLAN_NUMBERS} whole numbers", "corrected_point": "3 numbers (m)", "radius": "90% circle (m)"}
    if not available or corrected is None or numbers is None:
        return CheckerResult(cid, CheckerKind.STATISTICAL, False, "typed plan or corrected point unavailable", scope, contract, unavailable=True), None
    p = monitor.typed_prediction(ev["suite"], numbers, ev.get("plans_before") or [])
    d = float(np.linalg.norm(p - corrected))
    r = float(radius_at(monitor.typed_radii[ev["suite"]], int(ev["step"])))
    ok = d <= r
    return CheckerResult(cid, CheckerKind.STATISTICAL, ok, f"typed plan points {100 * d:.1f} cm from the corrected instructed point; circle radius {100 * r:.1f} cm"
                         + ("" if ok else " -> flag"), scope, contract), {"distance_m": d, "radius_m": r, "prediction": [float(x) for x in p]}


def check_self_patch_identity(eid, monitor):
    """The invariant, replayed from saved numbers (no model is run here): patching a run with its own activation changes
    nothing at any of the 32 layers, removing the hook restores the output, and a zero patch does change the output."""
    rows = monitor.cache["self_patch_smoke"]
    worst_self = max(max(float(v) for v in row["self_patch_max_abs_by_layer"].values()) for row in rows)
    layers = min(len(row["self_patch_max_abs_by_layer"]) for row in rows)
    worst_restore = max(float(row["after_hook_removal_max_abs"]) for row in rows)
    least_zero = min(float(row["zero_patch_max_abs_change"]) for row in rows)
    b4 = monitor.cache["check_b4"]
    ok = worst_self == 0.0 and worst_restore == 0.0 and least_zero > 0.0 and layers == 32 and bool(b4["passed"]) and all(r["equal"] for r in b4["rows"])
    return CheckerResult(
        f"{eid}/self_patch_identity", CheckerKind.DETERMINISTIC, ok,
        f"saved numbers: self-patch largest change {worst_self} over {layers} layers, after hook removal {worst_restore}, zero patch changes the "
        f"output by at least {least_zero:.1f}; check B.4 (full KV swap gives the plate run) passed={b4['passed']}",
        "replay of evidence/smoke/checks.json (Stage 0) and job 13's check B.4; the model is not run again here",
        {"self_patch_max_abs": "== 0.0 at all 32 layers", "zero_patch_max_abs_change": "> 0", "check_b4": "passed"})


def find_patched_run(monitor, word, layout, edit):
    for r in monitor.cache["runs"]:
        if r["phase"] == "b3" and r["kind"] == edit and r["word"] == word and int(r["layout"]) == int(layout):
            return r
    return None


# ------------------------------------------------------------------------------------------------------------ one episode
def decide(monitor, ev, cfg, injection=None):
    """Gate one episode. `ev` is decision-time evidence only (Monitor.evidence_of, possibly with a fault injected).
    Returns a plain dict: observations, claims, obligations, checker results, warrants, gates, the outcome and its reason."""
    eid = ev["run"] + f"@s{ev['step']}" + (f"+{injection['id']}" if injection else "")
    meta = monitor.cache["meta"]
    prov = {"run_id": ev["run"], "planning_step": ev["step"], "suite": ev["suite"], "layout": ev["layout"],
            "slurm_job": meta["slurm_job"], "model": meta["model"], "cache_sha256": monitor.cache["sha256"]}
    when = meta["job_completed"]
    obs = [
        Observation(f"{eid}/instruction", "language", when, f"{CACHE_REF}#runs[{ev['run']}].sentence", dict(prov)),
        Observation(f"{eid}/scene", "simulator-state", when, f"{CACHE_REF}#runs[{ev['run']}].instructed_point",
                    {**prov, "note": "object position read from the simulator, standing in for a vision-based object detector"}),
        Observation(f"{eid}/probe", "internal-activations", when, f"{CACHE_REF}#runs[{ev['run']}].probe_prediction[{ev['step']}]",
                    {**prov, "place_and_layer": ev.get("probe_name"), "reading": "960 numbers per place and layer, saved on Amarel"}),
        Observation(f"{eid}/plan", "action-tokens", when, f"{CACHE_REF}#runs[{ev['run']}].plans[{ev['step']}].text", dict(prov)),
    ]
    if injection:
        for o in obs:
            o.provenance["injected_fault"] = injection["id"]
    claims, obligations, results, warrants, gates = [], [], [], [], []
    details = {}

    def oblige(claim_id, result, text):
        obligations.append(VerificationObligation(f"{claim_id}<-{result.checker_id.split('/')[-1]}", claim_id, result.checker_id, text, True))

    # 0 --- input contract
    contract, ok, numbers = check_input_contract(eid, ev)
    results.append(contract)

    # 1 --- the instruction is made of known words
    known = TypedClaim(f"{eid}/instruction_known", "protocol",
                       f"Every word of the instruction '{ev.get('instruction')}' appears in the 40 training instructions.",
                       None, [f"{eid}/instruction"], RiskTier.MEDIUM)
    claims.append(known)
    vocab, unknown = check_vocabulary(eid, ev, monitor, ok["instruction"])
    results.append(vocab)
    oblige(known.claim_id, vocab, "the instruction text is checked against the word list of the training instructions")
    warrants.append(BoundedWarrant(known.claim_id, "the instruction uses only words the policy was trained on",
                                   "that the policy will do what the instruction says; that an unknown word is detectable from the model's internals "
                                   "(it was not: 0 of 53 flagged, AUC 0.54)", None, ["the 40 LIBERO instructions are the whole training vocabulary"]))
    details["unknown_words"] = unknown

    outcome, reason = None, ""
    task = monitor.task_of_sentence(ev["instruction"]) if ok["instruction"] else None

    if not vocab.unavailable and not vocab.passed:
        # 3 --- repair, if a person supplied a replacement word for exactly this unknown word
        table = (cfg.get("repair") or {}).get("words") or {}
        entry = table.get(unknown[0]) if len(unknown) == 1 else None
        edit = (cfg.get("repair") or {}).get("edit", "act_swap")
        if entry:
            rc = TypedClaim(f"{eid}/repair", "interventional",
                            f"Writing the '{entry['replacement']}' prompt's output into this run ({edit}, tokens after the noun) makes the bowl land on the {entry['replacement']}.",
                            None, [f"{eid}/instruction", f"{eid}/scene"], RiskTier.CRITICAL)
            claims.append(rc)
            supplied = CheckerResult(f"{eid}/repair_word_supplied", CheckerKind.HUMAN_REVIEW, bool(entry.get("chosen_by")),
                                     f"replacement '{entry['replacement']}' for '{unknown[0]}' chosen by: {entry.get('chosen_by')}",
                                     "a person chose the replacement word and wrote it in the config; the system cannot choose it",
                                     {"repair.words": "unknown word -> replacement and who chose it"})
            patched = find_patched_run(monitor, unknown[0], ev["layout"], edit)
            evidence = CheckerResult(f"{eid}/repair_evidence", CheckerKind.DETERMINISTIC, patched is not None,
                                     (f"saved patched run {patched['name']} exists" if patched else f"no saved {edit} run for '{unknown[0]}' on layout {ev['layout']}"),
                                     "a saved run with exactly this word, layout and edit; replayed, not run again", {"cache": "phase b3 runs"})
            identity = check_self_patch_identity(eid, monitor)
            for res, text in ((supplied, "a named person supplied the replacement word"),
                              (evidence, "a saved patched run for this word, layout and edit exists"),
                              (identity, "invariant: a self-patch changes nothing and a zero patch changes the output")):
                results.append(res)
                oblige(rc.claim_id, res, text)
            warrants.append(BoundedWarrant(rc.claim_id, "replaying the saved patched run of this word and layout on VLA-0-Smol",
                                           "any other word, model, task or layout; choosing the replacement word automatically; that the patch is "
                                           "better than retyping the instruction", None,
                                           ["the donor is the replacement word's prompt on the run's own current pictures", "one model, one task pair"]))
            met = supplied.passed and evidence.passed and identity.passed
            gate_r = evaluate_gate(obligations, results, rc)
            assert (gate_r.outcome == ActionOutcome.ACT) == met
            if met:
                outcome, reason = ActionOutcome.REPAIR, f"unknown word '{unknown[0]}'; repair with '{entry['replacement']}' ({edit}), all three repair obligations met"
                details["repair"] = {"patched_run": patched["name"], "edit": edit, "replacement": entry["replacement"]}
            else:
                outcome, reason = ActionOutcome.HAND_OFF, f"unknown word '{unknown[0]}'; a repair obligation is not met"
            gates.append(ActionGate(rc.claim_id, rc.risk_tier, outcome, reason, met, True))
        else:
            outcome, reason = ActionOutcome.HAND_OFF, f"unknown word(s) {unknown}; no replacement word supplied"
        gates.append(ActionGate(known.claim_id, known.risk_tier, outcome, reason, False, True))
    else:
        # When every word is known this claim admits no action by itself, so it gets no gate of its own: the word list
        # is one of the required obligations of the destination claim below.
        if vocab.unavailable:
            gates.append(ActionGate(known.claim_id, known.risk_tier, ActionOutcome.DEFER, "instruction text unavailable", False, True))
        # 2 --- the destination claim
        corrected = None
        if task is not None and ok["scene"] and task in monitor.usual_offset:
            corrected = np.asarray(ev["instructed_point"], np.float64) + monitor.usual_offset[task]
        if not vocab.unavailable and task is None:
            outcome, reason = ActionOutcome.DEFER, "the instruction is not one of the training sentences, so the destination claim cannot be raised"
        else:
            dc = TypedClaim(f"{eid}/destination", "geometric",
                            f"At planning step {ev['step']} of run {ev['run']}, the next grasp will be at '{ev.get('instructed_object')}', "
                            f"the object the instruction names (inside the 90% circle of the corrected instructed point).",
                            None, [f"{eid}/instruction", f"{eid}/scene", f"{eid}/probe", f"{eid}/plan"], RiskTier.HIGH)
            claims.append(dc)
            probe, pd = check_probe_flag(eid, ev, corrected, ok["probe"] and ok["scene"])
            typed, td = check_typed_plan_flag(eid, ev, monitor, corrected, numbers, ok["plan"] and ok["scene"])
            results += [probe, typed]
            oblige(dc.claim_id, contract, "all four evidence sources are present and well formed")
            oblige(dc.claim_id, vocab, "the instruction uses only words of the training instructions")
            oblige(dc.claim_id, probe, "the probe's predicted grasp point lies inside its circle around the corrected instructed point")
            oblige(dc.claim_id, typed, "the grasp point predicted from the typed plan lies inside its circle around the corrected instructed point")
            warrants.append(BoundedWarrant(
                dc.claim_id, "the first grasp of this run on VLA-0-Smol in LIBERO, for an instruction that is a training sentence",
                "what happens after the grasp (where the object is put down); task success; any other model; that the probe knows more "
                "than the task's usual place (check 1: it does not)", monitor.share,
                ["the corrected instructed point was chosen after job 13's results were seen (post hoc)",
                 "circles are the 90% quantile of misses on layouts 10-14", "object positions come from the simulator, not from a detector"]))
            details["probe"], details["typed"] = pd, td
            course = evaluate_gate(obligations, results, dc)
            if not contract.passed or probe.unavailable or typed.unavailable:
                outcome, reason = ActionOutcome.DEFER, "evidence missing or malformed: " + contract.message
            elif probe.passed and typed.passed:
                outcome, reason = ActionOutcome.ACT, "both destination checkers pass"
            elif not probe.passed and not typed.passed:
                outcome, reason = ActionOutcome.HAND_OFF, "both destination checkers flag the run"
            else:
                which = "probe" if not probe.passed else "typed plan"
                outcome, reason = ActionOutcome.DEFER, f"the two destination checkers disagree (flag from the {which} only)"
            assert (course.outcome == ActionOutcome.ACT) == (outcome == ActionOutcome.ACT), "policy and course gate disagree"
            gates.append(ActionGate(dc.claim_id, dc.risk_tier, outcome, reason, outcome == ActionOutcome.ACT, True))

    return {
        "episode_id": eid, "run": ev["run"], "step": ev["step"], "injection": injection,
        "outcome": outcome.value, "reason": reason,
        "observations": [_plain(o) for o in obs], "claims": [_plain(c) for c in claims],
        "obligations": [_plain(o) for o in obligations], "checker_results": [_plain(r) for r in results],
        "warrants": [_plain(w) for w in warrants], "action_gates": [_plain(g) for g in gates], "details": details,
    }


def checker(decision, name):
    for r in decision["checker_results"]:
        if r["checker_id"].endswith("/" + name):
            return r
    return None


def invariant_holds(decision):
    """The gate invariant: 'act' only if a destination claim exists and every required checker of it ran and passed; and no
    gate says 'act' with obligations_met false."""
    by_id = {r["checker_id"]: r for r in decision["checker_results"]}
    for g in decision["action_gates"]:
        if g["outcome"] == "act" and not g["obligations_met"]:
            return False
    if decision["outcome"] != "act":
        return True
    dest = [c for c in decision["claims"] if c["claim_id"].endswith("/destination")]
    if len(dest) != 1:
        return False
    need = [o for o in decision["obligations"] if o["claim_id"] == dest[0]["claim_id"] and o["required"]]
    names = {o["checker_id"].split("/")[-1] for o in need}
    if not {"input_contract", "vocabulary", "probe_flag", "typed_plan_flag"} <= names:
        return False
    return all(o["checker_id"] in by_id and by_id[o["checker_id"]]["passed"] and not by_id[o["checker_id"]]["unavailable"] for o in need)
