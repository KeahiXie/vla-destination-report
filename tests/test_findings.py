"""Section 3 of the report: every number recounted from the saved runs matches the report."""
import json
import subprocess
import sys

from scripts.findings_check import ROOT


def test_findings_cache_and_every_number_match():
    out = subprocess.run([sys.executable, "-m", "scripts.findings_check"], cwd=ROOT, capture_output=True, text=True)
    assert out.returncode == 0, out.stdout[-2000:] + out.stderr[-2000:]
    saved = json.loads((ROOT / "experiments/findings.json").read_text())
    assert saved["all_match"] and saved["runs"] == 23808
