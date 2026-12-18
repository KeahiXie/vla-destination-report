"""The package computes numbers of evidence/experiment_H again from the cache. If these fail, the cache or the fitting
code no longer matches the saved results that the report quotes."""
import numpy as np

from src.evaluate import auc, calibration, circles, flag_table
from src.monitor.core import radius_at, used_normal
from src.monitor.pipeline import group_runs


def ok_runs(monitor):
    return [r for r in group_runs(monitor, "normal") if used_normal(r, monitor.cache)]


def wrong(monitor, group):
    return [r for r in monitor.cache["runs"] if r["group"] == group and r["wrong_run"]]


def test_check_2_probe_flag_counts(monitor):
    """checks_after_job13/checks.md, check 2: 171 of 171, 115 of 115, 0 of 53; false alarms 13 of 178 (job 13's rule: 66)."""
    assert flag_table(monitor, wrong(monitor, "other_object"))["probe_flag"].sum() == 171
    assert flag_table(monitor, wrong(monitor, "moved_object"))["probe_flag"].sum() == 115
    assert flag_table(monitor, wrong(monitor, "word"))["probe_flag"].sum() == 0
    assert flag_table(monitor, ok_runs(monitor))["probe_flag"].sum() == 13
    assert flag_table(monitor, ok_runs(monitor), "instructed")["probe_flag"].sum() == 66


def test_probe_circles_recomputed_equal_the_saved_ones(monitor):
    """The probe's 90% circles, computed again from its saved predictions on the choosing layouts, are job 13's radii."""
    radii = circles(monitor, 0.9)["probe"]
    worst = 0.0
    for r in monitor.cache["runs"]:
        if r["group"] in ("normal", "other_object", "moved_object"):
            for step in (0, 1, 2):
                if step < len(r["probe_radius"]) and r["probe_radius"][step] is not None:
                    worst = max(worst, abs(radius_at(radii[r["suite"]], step) - r["probe_radius"][step]))
    assert worst < 1e-12


def test_check_1_the_probe_does_not_beat_the_usual_place(monitor):
    """STATUS.md, check 1: median miss of the probe 4.8 / 2.7 / 5.2 / 5.7 cm, of the task's usual place 1.8 / 1.5 / 1.9 / 2.0 cm."""
    c = calibration(monitor, ok_runs(monitor))
    want = {"libero_goal": (4.8, 1.8, 3, 44), "libero_object": (2.7, 1.5, 11, 43), "libero_spatial": (5.2, 1.9, 2, 45), "libero_10": (5.7, 2.0, 3, 46)}
    for suite, (probe, usual, nearer, n) in want.items():
        row = c[suite]
        assert (row["probe: median miss (cm)"], row["task's usual place: median miss (cm)"]) == (probe, usual)
        assert (row["probe nearer than the usual place"]["count"], row["runs"]) == (nearer, n)
        assert row["task's usual place: median miss (cm)"] < row["probe: median miss (cm)"]


def test_typed_plan_tells_wrong_from_right_and_the_probe_does_not(monitor):
    """typed_moves_test: AUC at planning step 0, probe 0.63, typed moves (same training) 0.96."""
    changed = [r for r in monitor.cache["runs"] if r["group"] in ("other_object", "moved_object")]
    t = flag_table(monitor, changed)
    is_wrong = np.array([bool(r["wrong_run"]) for r in changed])
    assert (is_wrong.sum(), (~is_wrong).sum()) == (286, 34)
    assert round(auc(t["probe_distance"], is_wrong), 2) == 0.63
    assert round(auc(t["typed_distance"], is_wrong), 2) == 0.96


def test_typed_plan_median_miss_is_the_saved_one(monitor):
    c = calibration(monitor, ok_runs(monitor))
    assert [c[s]["typed plan: median miss (cm)"] for s in ("libero_goal", "libero_object", "libero_spatial", "libero_10")] == [10.2, 8.8, 12.6, 24.8]


def test_part_b_repair_counts(monitor):
    """STATUS.md, Part B, layouts 31 to 39: no edit 1 of 9, activation swap 9 of 9, KV swap 9 of 9, random edit 2 of 9."""
    from src.evaluate import task_performance
    row = task_performance(monitor)["repair_runs_bowl_on_plate"]["layouts_31_to_39 (the word was not chosen on these)"]
    assert [row[k]["count"] for k in ("no_edit", "act_swap", "kv_swap", "random")] == [1, 9, 9, 2]
    assert all(row[k]["of"] == 9 for k in row)
