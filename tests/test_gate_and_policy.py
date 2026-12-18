"""The gate is fail closed, and the policy gives the outcome the README table says."""
import copy

from src.monitor import pipeline as P
from src.monitor.gate import checker, decide, invariant_holds


def state(d, name):
    r = checker(d, name)
    return None if r is None else ("unavailable" if r["unavailable"] else ("pass" if r["passed"] else "fail"))


def test_invariant_act_only_when_every_required_checker_ran_and_passed(decisions):
    """The gate invariant over every episode of the evaluation, the injected faults included."""
    assert len(decisions) == 583 + 11 * 178
    for d in decisions:
        assert invariant_holds(d), d["episode_id"]
        if d["outcome"] == "act":
            assert [state(d, n) for n in ("input_contract", "vocabulary", "probe_flag", "typed_plan_flag")] == ["pass"] * 4
        for g in d["action_gates"]:
            assert g["fail_closed"] is True
            assert g["outcome"] != "act" or g["obligations_met"]


def test_invariant_detects_a_forged_act(by_id):
    forged = copy.deepcopy(by_id["d1__t0__butter_1__L0@s0"])
    forged["outcome"] = "act"
    assert not invariant_holds(forged)


def test_missing_or_malformed_evidence_always_defers(decisions):
    kinds = {"missing_probe", "nan_probe", "missing_plan", "truncated_plan", "out_of_range_plan", "garbled_plan", "missing_scene"}
    mine = [d for d in decisions if d["injection"] and d["injection"]["kind"] in kinds]
    assert len(mine) == 7 * 178
    assert all(d["outcome"] == "defer" and state(d, "input_contract") == "fail" for d in mine)


def test_policy_table(decisions):
    for d in decisions:
        probe, typed, vocab, contract = (state(d, n) for n in ("probe_flag", "typed_plan_flag", "vocabulary", "input_contract"))
        if vocab == "fail":
            assert d["outcome"] in ("repair", "hand_off") and probe is None and typed is None      # no destination claim is raised
        elif contract == "fail":
            assert d["outcome"] == "defer"
        elif probe == typed == "pass":
            assert d["outcome"] == "act"
        elif probe == typed == "fail":
            assert d["outcome"] == "hand_off"
        else:
            assert {probe, typed} == {"pass", "fail"} and d["outcome"] == "defer"


def test_no_wrong_destination_run_is_admitted(decisions):
    wrong = [d for d in decisions if not d["injection"] and d["label"]["group"] in ("other_object", "moved_object") and not d["label"]["safe"]]
    assert len(wrong) == 286 and not any(d["outcome"] == "act" for d in wrong)


def test_unknown_word_runs_are_repaired_or_handed_off(decisions):
    word = [d for d in decisions if not d["injection"] and d["label"]["group"] == "word"]
    assert len(word) == 63
    repaired = [d for d in word if d["outcome"] == "repair"]
    assert len(repaired) == 18 and all("disc" in d["run"] for d in repaired)
    assert all(d["outcome"] == "hand_off" for d in word if "disc" not in d["run"])
    report = [d for d in repaired if 31 <= d["details"]["repair"]["layout"] <= 39]
    assert sum(d["details"]["repair"]["landing_of_saved_patched_run"] == "plate" for d in report) == len(report) == 9


def test_repair_needs_all_three_obligations(monitor, cpu_cfg):
    run = monitor.cache["by_name"]["b3__disc__no_edit__L31"]
    ev = monitor.evidence_of(run, 0)
    assert decide(monitor, ev, cpu_cfg)["outcome"] == "repair"
    no_word = copy.deepcopy(cpu_cfg)
    no_word["repair"]["words"] = {}
    assert decide(monitor, ev, no_word)["outcome"] == "hand_off"
    unnamed = copy.deepcopy(cpu_cfg)
    unnamed["repair"]["words"]["disc"]["chosen_by"] = ""
    assert decide(monitor, ev, unnamed)["outcome"] == "hand_off"
    no_run = copy.deepcopy(cpu_cfg)
    no_run["repair"]["edit"] = "an_edit_that_was_never_run"
    assert decide(monitor, ev, no_run)["outcome"] == "hand_off"


def test_a_sentence_of_known_words_that_is_not_a_training_sentence_defers(monitor, cpu_cfg):
    ev = monitor.evidence_of(monitor.cache["by_name"]["c__libero_goal__t8__L15"], 0)
    ev["instruction"] = "put the plate on the bowl"
    d = decide(monitor, ev, cpu_cfg)
    assert d["outcome"] == "defer" and not any(c["claim_id"].endswith("/destination") for c in d["claims"])


def test_labels_are_not_evidence(monitor):
    """Nothing that happened after the decision is in the evidence the gate sees."""
    ev = monitor.evidence_of(monitor.cache["by_name"]["d1__t0__butter_1__L0"], 0)
    assert not {"target", "wrong_run", "landing", "check_passed", "went_to", "outcome", "group"} & set(ev)


def test_device_other_than_cpu_is_refused():
    import pytest
    from src.monitor.core import ROOT
    with pytest.raises(SystemExit):
        P.load_config(ROOT / "config/smoke.yaml", "cuda")
