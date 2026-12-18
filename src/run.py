"""Run the destination gate over the episodes of a config and write the receipt, the trace and compute.json.

    python -m src.run --config config/smoke.yaml --device cpu     # 12 episodes, one of each kind, about a second
    python -m src.run --config config/cpu.yaml --device cpu       # every episode (the CPU baseline)

Nothing is loaded but the cache file: no model, no simulator, no GPU, no network.
"""
import argparse
import json
import time


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m src.run")
    parser.add_argument("--config", required=True)
    parser.add_argument("--device", default="cpu")
    args = parser.parse_args(argv)
    start = time.perf_counter()
    from src.monitor import pipeline as P
    cfg = P.load_config(args.config, args.device)
    P.set_threads(cfg)
    from src.monitor.receipt import write_receipts
    monitor = P.build_monitor(cfg)
    decisions = P.run_all(monitor, cfg)
    trace_sha = P.write_trace(cfg["outputs"]["trace"], decisions, cfg, monitor)
    summary = {"episodes": len(decisions), "outcomes": P.count(decisions), "trace_sha256": trace_sha,
               "note": "the receipt lists the showcase episodes in full; every episode of the run is one line of the trace"}
    receipts = write_receipts(P.receipt_episodes(decisions, cfg, monitor), cfg, monitor, summary)
    row = P.record_compute(cfg["outputs"]["compute"], cfg["run_id"], cfg, monitor, time.perf_counter() - start, {"episodes": len(decisions)})
    print(f"run {cfg['run_id']}: {len(decisions)} episodes, outcomes {json.dumps(summary['outcomes'])}")
    width = max(len(d["episode_id"]) for d in decisions) if len(decisions) <= 40 else 0
    if width:
        for d in decisions:
            print(f"  {d['episode_id']:<{width}}  {d['outcome']:<9} {d['reason']}")
    print(f"receipts: {', '.join(receipts)}   trace: {cfg['outputs']['trace']} (sha256 {trace_sha[:12]})")
    print(f"wall time {row['wall_time_seconds']} s, peak memory {row['peak_memory_mb']} MB, device cpu, threads {row['cpu_threads']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
