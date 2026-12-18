"""Each checker on hand-made evidence."""
import copy

import numpy as np

from src.monitor.core import parse_plan
from src.monitor.gate import check_input_contract, check_probe_flag, check_self_patch_identity, check_typed_plan_flag, check_vocabulary

GOOD_PLAN = " ".join(["255"] * 56)


def evidence(monitor, name="c__libero_goal__t8__L15"):
    return monitor.evidence_of(monitor.cache["by_name"][name], 0)


def test_parse_plan_accepts_only_56_whole_numbers_in_range():
    assert parse_plan(GOOD_PLAN)[0].shape == (56,)
    for bad in (None, "", " ".join(["255"] * 55), GOOD_PLAN + " 1", GOOD_PLAN.replace("255", "512", 1), GOOD_PLAN.replace("255", "-1", 1),
                GOOD_PLAN.replace("255", "2.5", 1), GOOD_PLAN.replace("255", "x", 1)):
        assert parse_plan(bad)[0] is None


def test_input_contract_passes_on_saved_evidence_and_names_what_is_missing(monitor):
    ev = evidence(monitor)
    assert check_input_contract("e", ev)[0].passed
    for field, word in (("probe_prediction", "probe"), ("plan_text", "plan"), ("instructed_point", "instructed point"), ("instruction", "instruction")):
        broken = copy.deepcopy(ev)
        broken[field] = None
        result, ok, _ = check_input_contract("e", broken)
        assert not result.passed and word in result.message
    for value in ([float("nan")] * 3, [0.0, 0.0], [float("inf"), 0.0, 0.0], "text"):
        broken = copy.deepcopy(ev)
        broken["probe_prediction"] = value
        assert not check_input_contract("e", broken)[0].passed


def test_vocabulary_checker(monitor):
    ev = evidence(monitor)
    assert check_vocabulary("e", ev, monitor, True)[0].passed
    for word in ("disc", "tray", "disk", "pan", "mat", "pad"):
        ev["instruction"] = f"put the bowl on the {word}"
        result, unknown = check_vocabulary("e", ev, monitor, True)
        assert not result.passed and unknown == [word]
    assert check_vocabulary("e", ev, monitor, False)[0].unavailable
    for sentence in monitor.sentence_task:                      # no training instruction is flagged
        ev["instruction"] = sentence
        assert check_vocabulary("e", ev, monitor, True)[0].passed


def test_probe_flag_is_a_distance_against_a_radius(monitor):
    ev = evidence(monitor)
    corrected = np.array(ev["probe_prediction"])
    assert check_probe_flag("e", ev, corrected, True)[0].passed                       # distance 0
    far = corrected + np.array([ev["probe_radius"] * 1.01, 0.0, 0.0])
    assert not check_probe_flag("e", ev, far, True)[0].passed
    assert check_probe_flag("e", ev, None, True)[0].unavailable
    assert check_probe_flag("e", ev, corrected, False)[0].unavailable


def test_typed_plan_flag_uses_only_the_typed_numbers(monitor):
    ev = evidence(monitor)
    numbers = parse_plan(ev["plan_text"])[0]
    point = monitor.typed_prediction(ev["suite"], numbers, [])
    assert check_typed_plan_flag("e", ev, monitor, point, numbers, True)[0].passed
    assert not check_typed_plan_flag("e", ev, monitor, point + 5.0, numbers, True)[0].passed
    changed = copy.deepcopy(ev)
    changed["probe_prediction"] = [9.0, 9.0, 9.0]                # the probe's reading has no say in this checker
    a = check_typed_plan_flag("e", ev, monitor, point + 0.01, numbers, True)[1]
    b = check_typed_plan_flag("e", changed, monitor, point + 0.01, numbers, True)[1]
    assert a == b
    assert check_typed_plan_flag("e", ev, monitor, point, None, True)[0].unavailable


def test_self_patch_identity_invariant(monitor):
    """The saved Stage 0 numbers: a self-patch changes nothing at any of the 32 layers; a zero patch does change the output."""
    assert check_self_patch_identity("e", monitor).passed
    rows = monitor.cache["self_patch_smoke"]
    assert len(rows) >= 2
    for row in rows:
        assert len(row["self_patch_max_abs_by_layer"]) == 32
        assert all(v == 0.0 for v in row["self_patch_max_abs_by_layer"].values())
        assert row["zero_patch_max_abs_change"] > 1.0 and row["after_hook_removal_max_abs"] == 0.0
    broken = copy.deepcopy(monitor.cache["self_patch_smoke"])
    broken[0]["self_patch_max_abs_by_layer"]["16"] = 1e-6

    class Fake:
        cache = {**monitor.cache, "self_patch_smoke": broken}
    assert not check_self_patch_identity("e", Fake).passed
