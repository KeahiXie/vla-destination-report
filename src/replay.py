"""Deterministic replay: decide every episode of a saved trace again from the cache and compare line by line.

    python -m src.replay experiments/trace_cpu.jsonl

Exit code 0 when every line is the same (outcome, every checker's result, every number to the saved 6 decimals), 1 otherwise.
"""
import argparse
import json
import sys


TOLERANCE = 2e-6     # numbers are saved to 6 decimals (1 micrometre); another machine's linear algebra may round the last one differently


def same(a, b):
    """Equal, with saved numbers allowed to differ in their last decimal. Outcomes, reasons' checker states and ids must be identical."""
    if isinstance(a, float) or isinstance(b, float):
        return isinstance(a, (int, float)) and isinstance(b, (int, float)) and abs(a - b) <= TOLERANCE
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(k == "reason" or same(a[k], b[k]) for k in a)     # the reason text repeats rounded numbers
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    return a == b


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m src.replay")
    parser.add_argument("trace")
    args = parser.parse_args(argv)
    from src.monitor import pipeline as P
    from src.monitor.core import ROOT
    path = ROOT / args.trace
    lines = [json.loads(x) for x in path.read_text().splitlines()]
    head, saved = lines[0], lines[1:]
    cfg = P.load_config(ROOT / head["config"], "cpu")
    problems = []
    if cfg["_sha256"] != head["config_sha256"]:
        problems.append("the config file has changed since the trace was written")
    P.set_threads(cfg)
    monitor = P.build_monitor(cfg)
    if monitor.cache["sha256"] != head["cache_sha256"]:
        problems.append("the cache file has changed since the trace was written")
    again = [json.loads(json.dumps(P.trace_line(d), sort_keys=True)) for d in P.run_all(monitor, cfg)]
    if len(again) != len(saved):
        problems.append(f"{len(saved)} episodes in the trace, {len(again)} now")
    different = [a["episode_id"] for a, b in zip(again, saved) if not same(a, b)]
    if different:
        problems.append(f"{len(different)} episodes differ, first: {different[0]}")
    if problems:
        print("REPLAY DIFFERS:", *problems, sep="\n  ", file=sys.stderr)
        return 1
    print(f"REPLAY IDENTICAL: {len(saved)} episodes of {args.trace} decided again from the cache, every line the same")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
