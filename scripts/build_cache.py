"""Pack what the CPU package needs from job 13's saved files into one small cache file. Run once, on the machine that
holds evidence/ (it needs no model, no simulator and no network). Nothing under evidence/ is changed.

    python scripts/build_cache.py

Reads   evidence/experiment_H/job13/runs/*/*/record.json   (instruction, object positions, typed plans, outcome)
        evidence/experiment_H/job13/part_E/predictions.json (probe prediction, circle radius, target point per step)
        evidence/experiment_H/job13/part_E/part_E.json       (which tasks the model can do)
        evidence/experiment_H/job13/part_B/check_b4.json, chosen_word.json
        evidence/smoke/checks.json                           (Stage 0 self-patch identity numbers)
Writes  data/cache/job13_cache.json.gz and data/cache/MANIFEST.json (sizes and SHA-256 of every source and output).
"""
import gzip
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JOB = ROOT / "evidence/experiment_H/job13"
OUT = ROOT / "data/cache"

RECORD_KEYS = ["name", "part", "kind", "suite", "task_id", "task_language", "layout", "start", "sentence", "word",
               "instruction_suite", "instruction_task_id", "instructed_object", "instructed_object_how", "instructed_point",
               "movable_objects", "outcome", "landing", "check_passed", "own_check_passed", "wrong_run", "wrong_run_why",
               "planning_steps", "moves", "invalid_plan", "device", "node"]


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    sources = {}
    preds = {}
    f = JOB / "part_E/predictions.json"
    sources[str(f.relative_to(ROOT))] = sha(f)
    for p in json.loads(f.read_text()):
        preds[p["run"]] = p
    record_hash = hashlib.sha256()
    runs = []
    for f in sorted((JOB / "runs").glob("*/*/record.json")):
        raw = f.read_bytes()
        record_hash.update(f.relative_to(JOB).as_posix().encode() + b"\0" + hashlib.sha256(raw).digest())
        r = json.loads(raw)
        p = preds[r["name"]]
        run = {k: r.get(k) for k in RECORD_KEYS}
        run["phase"] = f.parent.parent.name
        run["group"] = p["group"]
        run["probe_name"] = p["probe"]
        first = r.get("first_close") or {}
        run["went_to"] = first.get("went_to")
        run["first_close_command_move"] = first.get("first_close_command_move")
        run["plans"] = [{"text": q["text"], "valid": bool(q["valid"])} for q in r["plans"]]
        run["probe_prediction"] = p["prediction"]
        run["probe_radius"] = p["radius"]
        run["target"] = p["target"]
        runs.append(run)
    assert len(runs) == len(preds) == 1250, (len(runs), len(preds))
    sources["evidence/experiment_H/job13/runs/*/*/record.json (1250 files, hash of names and hashes)"] = record_hash.hexdigest()

    extra = {}
    for key, rel in (("part_e", "evidence/experiment_H/job13/part_E/part_E.json"),
                     ("check_b4", "evidence/experiment_H/job13/part_B/check_b4.json"),
                     ("chosen_word", "evidence/experiment_H/job13/part_B/chosen_word.json"),
                     ("self_patch_smoke", "evidence/smoke/checks.json")):
        sources[rel] = sha(ROOT / rel)
        extra[key] = json.loads((ROOT / rel).read_text())
    cache = {
        "meta": {
            "what": "job 13 of Experiment H (VLA-0-Smol, LIBERO), saved on Amarel, packed for CPU replay",
            "slurm_job": "65069176", "node": "gpuk009.amarel.rutgers.edu", "gpu": "L40S",
            "job_completed": "2026-12-11T22:42:07-05:00",
            "model": "Robot-Learning-Collective/VLA-0-Smol", "model_revision": "551fe3d5d3debb6532f0675a7a68b3b245ead4d8",
            "units": "positions in metres, simulator world frame; typed plans are the model's own 56 numbers per planning step",
        },
        "can_do": {k: bool(v["can_do"]) for k, v in extra["part_e"]["can_do"].items()},
        "check_b4": {"passed": extra["check_b4"]["passed"], "word": extra["check_b4"]["word"],
                     "rows": [{"layout": r["layout"], "equal": r["equal"]} for r in extra["check_b4"]["rows"]]},
        "chosen_word": {k: extra["chosen_word"][k] for k in ("chosen_word", "rule", "counts")},
        "self_patch_smoke": extra["self_patch_smoke"],
        "runs": runs,
    }
    out = OUT / "job13_cache.json.gz"
    data = json.dumps(cache, separators=(",", ":"), sort_keys=True).encode()
    with open(out, "wb") as fh:
        with gzip.GzipFile(fileobj=fh, mode="wb", mtime=0, filename="") as gz:   # mtime 0: the same bytes every time
            gz.write(data)
    manifest = {"cache": {"path": "data/cache/job13_cache.json.gz", "bytes": out.stat().st_size, "sha256": sha(out),
                          "json_sha256": hashlib.sha256(data).hexdigest(), "runs": len(runs)},
                "sources": sources, "built_by": "scripts/build_cache.py"}
    (OUT / "MANIFEST.json").write_text(json.dumps(manifest, indent=1) + "\n")
    print(json.dumps(manifest["cache"], indent=1))


if __name__ == "__main__":
    main()
