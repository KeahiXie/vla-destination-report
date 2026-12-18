"""Pack the saved GPU run records behind Section 3 of the report into one small file.

Not needed to reproduce the report: it needs the full evidence folder of the research repository
(github.com/KeahiXie/vla-readable-steerable, evidence/ is kept on the author's machine and Box, not in git).
It is kept here so anyone with that folder can rebuild data/cache/findings_runs.jsonl.gz and check its hash.

Sources (one record.json per simulator run, written by the GPU jobs):
  evidence/experiment_AB/main/runs/*/record.json        jobs 2 to 8, first 20 starting states (s10 to s19)
  evidence/experiment_AB_step3/main/runs/*/record.json  job 11, 35 new starting states (s22 to s39)
  evidence/experiment_H/job13/runs/b*/*/record.json     job 13 Part B, the unknown-word runs

Every field of a record is kept except the long ones (the typed plans, per-step state info, points).

Usage: python scripts/build_findings_cache.py --evidence <path to evidence/> --out data/cache/findings_runs.jsonl.gz
"""
import argparse
import gzip
import hashlib
import json
from pathlib import Path

SOURCES = [
    ("AB", "experiment_AB/main/runs/*/record.json"),
    ("AB_step3", "experiment_AB_step3/main/runs/*/record.json"),
    ("H_partB", "experiment_H/job13/runs/b*/*/record.json"),
]
KEEP_LISTS = {"layers", "parts"}


def slim(record):
    out = {}
    for k, v in record.items():
        if isinstance(v, dict):
            continue
        if isinstance(v, list) and k not in KEEP_LISTS:
            continue
        out[k] = v
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--evidence", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    ev = Path(a.evidence)
    rows, sources = [], {}
    for source, pattern in SOURCES:
        h = hashlib.sha256()
        files = sorted(ev.glob(pattern))
        for f in files:
            raw = f.read_bytes()
            h.update(f.relative_to(ev).as_posix().encode() + b"\0" + hashlib.sha256(raw).digest())
            row = slim(json.loads(raw))
            row["source"] = source
            row["run"] = f.parent.name
            rows.append(row)
        sources[f"evidence/{pattern} ({len(files)} files, hash of names and hashes)"] = h.hexdigest()
    rows.sort(key=lambda r: (r["source"], r["run"]))
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with gzip.GzipFile(out, "wb", mtime=0) as g:
        for r in rows:
            g.write((json.dumps(r, sort_keys=True) + "\n").encode())
    manifest = {"path": "data/cache/findings_runs.jsonl.gz", "bytes": out.stat().st_size,
                "sha256": hashlib.sha256(out.read_bytes()).hexdigest(), "runs": len(rows),
                "sources": sources, "built_by": "scripts/build_findings_cache.py"}
    out.with_name("FINDINGS_MANIFEST.json").write_text(json.dumps(manifest, indent=1) + "\n")
    print(json.dumps(manifest, indent=1))


if __name__ == "__main__":
    main()
