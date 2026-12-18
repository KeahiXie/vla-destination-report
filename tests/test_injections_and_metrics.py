"""Injected faults are deterministic, and the evaluator's headline numbers are the ones the report quotes."""
import copy

from src.evaluate import injection_metrics, policy_metrics, repair_metrics, split_half
from src.monitor.injections import KINDS, inject
from src.monitor.pipeline import group_runs
from src.monitor.core import used_normal


def test_injection_changes_a_copy_and_is_seeded(monitor):
    run = monitor.cache["by_name"]["c__libero_goal__t8__L15"]
    ev = monitor.evidence_of(run, 0)
    before = copy.deepcopy(ev)
    for kind in KINDS:
        spec = {"id": kind, "kind": kind, "sigma_m": 0.05}
        a, b = inject(monitor, run, ev, spec, 0), inject(monitor, run, ev, spec, 0)
        assert a == b or kind == "nan_probe"          # nan != nan
        assert a != before and ev == before
    assert inject(monitor, run, ev, {"id": "s", "kind": "probe_shift", "sigma_m": 0.05}, 0) != inject(monitor, run, ev, {"id": "s", "kind": "probe_shift", "sigma_m": 0.05}, 1)
    stale = inject(monitor, run, ev, {"id": "stale_plan", "kind": "stale_plan"}, 0)
    donor = monitor.cache["by_name"][stale["stale_plan_from"]]
    assert donor["task_id"] != run["task_id"] and donor["suite"] == run["suite"]


def test_headline_policy_numbers(decisions):
    p = policy_metrics(decisions)
    fa, ud = p["false_admissions"], p["unnecessary_deferrals"]
    assert fa["wrong-destination runs admitted (other object, moved object)"] == {"count": 0, "of": 286, "share": 0.0}
    assert fa["unknown-word runs that went wrong, admitted"]["count"] == 0
    assert fa["outside the claim: normal runs that failed their own task, admitted"] == {"count": 11, "of": 22, "share": 0.5}
    assert (ud["normal runs that did their task, not admitted"]["count"], ud["normal runs that did their task, not admitted"]["of"]) == (33, 178)
    assert ud["changed runs in which the robot did what was asked, not admitted"]["count"] == 34


def test_injection_and_repair_numbers(decisions, monitor):
    inj = injection_metrics(decisions)
    assert len(inj) == 11 and all(v["episodes"] == 178 for v in inj.values())
    assert inj["stale_plan"]["act"] == 99                       # a stale but well-formed plan is mostly NOT caught
    assert [inj[k]["not_admitted"]["count"] for k in ("probe_shift_2cm", "probe_shift_5cm", "probe_shift_10cm")] == [48, 111, 154]
    rep = repair_metrics(decisions, monitor)
    assert rep["layouts 31-39 (word not chosen on these)"]["bowl on the plate in the saved patched run"]["count"] == 9
    assert rep["layouts 22-30 (word chosen on these)"]["bowl on the plate in the saved patched run"]["count"] == 8


def test_split_half_holds_the_odd_layouts_back(monitor, cpu_cfg):
    groups = {"normal, ok": [r for r in group_runs(monitor, "normal") if used_normal(r, monitor.cache)]}
    for g in ("other_object", "moved_object"):
        groups[f"{g}, wrong"] = [r for r in monitor.cache["runs"] if r["group"] == g and r["wrong_run"]]
    s = split_half(monitor, groups, cpu_cfg)
    assert len(s["candidates"]) == 6
    even = min(s["candidates"], key=lambda r: (r["chosen_on_even_layouts"]["gate: balanced error"], abs(r["circle_share"] - 0.9)))
    assert (even["point"], even["circle_share"]) == (s["chosen"]["point"], s["chosen"]["circle_share"])
    scored = s["chosen_rule_scored_on_odd_layouts"]
    assert scored["wrong runs"] + s["candidates"][0]["chosen_on_even_layouts"]["wrong runs"] == 286
    assert scored["normal runs"] + s["candidates"][0]["chosen_on_even_layouts"]["normal runs"] == 178
