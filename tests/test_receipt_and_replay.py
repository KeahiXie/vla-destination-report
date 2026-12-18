"""The commands write receipts the course validator accepts in strict mode, and a run can be replayed exactly."""
import copy
import json
import sys

import pytest

from src.monitor.core import ROOT
from utilities.verification.validate import validate_receipt


@pytest.fixture(scope="module")
def smoke_outputs(tmp_path_factory):
    """Run the smoke command with its outputs redirected to a temporary folder (the files in experiments/ stay as they are)."""
    import yaml
    from src import run
    tmp = tmp_path_factory.mktemp("smoke")
    cfg = yaml.safe_load((ROOT / "config/smoke.yaml").read_text())
    cfg["outputs"] = {k: str(tmp / v.split("/")[-1]) for k, v in cfg["outputs"].items()}
    path = tmp / "smoke.yaml"
    path.write_text(yaml.safe_dump(cfg))
    assert run.main(["--config", str(path), "--device", "cpu"]) == 0
    return tmp, path


def test_smoke_receipts_are_valid_in_strict_mode(smoke_outputs):
    tmp, _ = smoke_outputs
    for name in ("receipt.json", "receipt_fail_closed.json"):
        receipt = json.loads((tmp / name).read_text())
        assert validate_receipt(receipt, strict=True) == []
        assert receipt["assignment"] == "project" and receipt["failures_injected"] and receipt["unwarranted_claims"]
    main = json.loads((tmp / "receipt.json").read_text())
    assert {"act", "defer", "hand_off", "repair"} == set(main["outcome_counts"])
    assert {c["risk_tier"] for c in main["claims"]} == {"medium", "high", "critical"}
    assert {c["claim_type"] for c in main["claims"]} == {"protocol", "geometric", "interventional"}
    kinds = {r["checker_kind"] for r in main["checker_results"]}
    assert {"deterministic", "statistical", "protocol", "human_review"} == kinds
    closed = json.loads((tmp / "receipt_fail_closed.json").read_text())
    assert set(closed["outcome_counts"]) == {"defer"} and any(r["unavailable"] for r in closed["checker_results"])


def test_every_claim_has_provenance_in_its_observations(smoke_outputs):
    tmp, _ = smoke_outputs
    receipt = json.loads((tmp / "receipt.json").read_text())
    sources = {o["source"]: o for o in receipt["observations"]}
    assert {o["modality"] for o in receipt["observations"]} == {"language", "simulator-state", "internal-activations", "action-tokens"}
    for claim in receipt["claims"]:
        assert claim["evidence_ids"] and all(e in sources for e in claim["evidence_ids"])
        for e in claim["evidence_ids"]:
            p = sources[e]["provenance"]
            assert {"run_id", "planning_step", "slurm_job", "cache_sha256"} <= set(p)
    probe = next(o for o in receipt["observations"] if o["modality"] == "internal-activations")
    assert "layer" in probe["provenance"]["place_and_layer"]


def test_the_validator_rejects_a_tampered_receipt(smoke_outputs):
    tmp, _ = smoke_outputs
    receipt = json.loads((tmp / "receipt.json").read_text())
    forged = copy.deepcopy(receipt)
    gate = next(g for g in forged["action_gates"] if g["outcome"] == "hand_off")
    gate["outcome"] = "act"                                                   # admit a flagged run
    assert any("fail-closed" in e for e in validate_receipt(forged, strict=True))
    dropped = copy.deepcopy(receipt)
    dropped["checker_results"] = [r for r in dropped["checker_results"] if not r["checker_id"].endswith("/probe_flag")]
    assert any("no corresponding" in e for e in validate_receipt(dropped, strict=True))
    closed = json.loads((tmp / "receipt_fail_closed.json").read_text())
    closed["action_gates"][0]["outcome"], closed["action_gates"][0]["obligations_met"] = "act", True
    assert any("unavailable" in e for e in validate_receipt(closed, strict=True))


def test_two_runs_write_the_same_bytes(smoke_outputs, tmp_path):
    """Deterministic: the receipt and the trace of a second run are byte for byte the first run's."""
    import yaml
    from src import run
    tmp, path = smoke_outputs
    cfg = yaml.safe_load(path.read_text())
    first = {k: open(v, "rb").read() for k, v in cfg["outputs"].items() if k != "compute"}
    assert run.main(["--config", str(path), "--device", "cpu"]) == 0
    second = {k: open(v, "rb").read() for k, v in cfg["outputs"].items() if k != "compute"}
    assert first == second


def test_replay_of_the_committed_traces():
    from src import replay
    for trace in ("experiments/trace_smoke.jsonl", "experiments/trace_cpu.jsonl"):
        if (ROOT / trace).exists():
            assert replay.main([trace]) == 0


def test_committed_receipts_are_valid():
    for name in ("experiments/receipt.json", "experiments/receipt_fail_closed.json"):
        if (ROOT / name).exists():
            assert validate_receipt(json.loads((ROOT / name).read_text()), strict=True) == []


def test_the_cpu_package_does_not_import_torch():
    import src.evaluate, src.replay, src.run          # noqa: F401, E401
    assert "torch" not in sys.modules and "lerobot" not in sys.modules
