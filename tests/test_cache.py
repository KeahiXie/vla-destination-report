"""The cache is the file the manifest says it is, and holds the runs job 13 made."""
import hashlib
import json
from collections import Counter

import pytest

from src.monitor.core import ROOT, load_cache, parse_plan, used_normal


def test_cache_matches_manifest():
    manifest = json.loads((ROOT / "data/cache/MANIFEST.json").read_text())
    raw = (ROOT / manifest["cache"]["path"]).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == manifest["cache"]["sha256"]
    assert len(raw) == manifest["cache"]["bytes"]


def test_a_changed_cache_is_refused(tmp_path):
    raw = bytearray((ROOT / "data/cache/job13_cache.json.gz").read_bytes())
    raw[-20] ^= 1
    bad = tmp_path / "cache.json.gz"
    bad.write_bytes(bytes(raw))
    with pytest.raises(ValueError, match="does not match MANIFEST"):
        load_cache(bad)


def test_run_counts_are_job_13s(monitor):
    runs = monitor.cache["runs"]
    assert len(runs) == 1250
    groups = Counter(r["group"] for r in runs)
    assert (groups["normal"], groups["other_object"], groups["moved_object"], groups["word"]) == (800, 200, 120, 63)
    assert sum(used_normal(r, monitor.cache) for r in runs) == 722                      # the normal runs Part E used
    wrong = Counter(r["group"] for r in runs if r["wrong_run"])
    assert (wrong["other_object"], wrong["moved_object"], wrong["word"]) == (171, 115, 53)
    assert all(v for v in monitor.cache["can_do"].values()) and len(monitor.cache["can_do"]) == 40


def test_every_valid_saved_plan_is_56_numbers_in_range(monitor):
    for r in monitor.cache["runs"]:
        for plan in r["plans"]:
            if plan["valid"]:
                numbers, why = parse_plan(plan["text"])
                assert numbers is not None, (r["name"], why)


def test_the_40_instructions_and_the_word_list(monitor):
    assert len(monitor.sentence_task) == 40
    assert {"plate", "stove", "bowl"} <= monitor.vocabulary
    assert not {"disc", "tray", "disk", "pan", "mat", "pad"} & monitor.vocabulary
