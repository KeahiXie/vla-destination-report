"""Config, the list of episodes, running the gate over them, the trace, compute.json."""
from __future__ import annotations

import hashlib
import json
import os
import platform
import resource
import sys
import time
from pathlib import Path

import numpy as np
import yaml

from src.monitor.core import ROOT, Monitor, load_cache
from src.monitor.gate import checker, decide, invariant_holds
from src.monitor.injections import KINDS, inject

GROUPS = ("normal", "other_object", "moved_object", "word")


def load_config(path, device):
    if device != "cpu":
        raise SystemExit(f"--device {device}: this package has only a CPU path (it replays saved runs; no model is loaded)")
    path = Path(path)
    cfg = yaml.safe_load(path.read_text())
    cfg["_path"] = str(path)
    cfg["_sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
    if cfg.get("device", "cpu") != "cpu":
        raise SystemExit("config: device must be cpu")
    for inj in cfg.get("injections", {}).get("list", []):
        if inj["kind"] not in KINDS:
            raise SystemExit(f"config: unknown injection kind {inj['kind']}")
    return cfg


def set_threads(cfg):
    """Called before the heavy numpy work; the thread count is a setting, so it is recorded in compute.json."""
    n = str(int(cfg.get("cpu_threads", 4)))
    for var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        os.environ.setdefault(var, n)
    return int(n)


def build_monitor(cfg):
    cache = load_cache(cfg["cache"]["path"], cfg["cache"]["manifest"])
    return Monitor(cache, cfg)


def group_runs(monitor, group):
    runs = monitor.cache["runs"]
    if group == "normal":
        return [r for r in runs if r["part"] == "C" and int(r["layout"]) in monitor.report]
    if group in ("other_object", "moved_object", "word"):
        return [r for r in runs if r["group"] == group]
    raise ValueError(group)


def list_episodes(monitor, cfg):
    """[(run, injection or None)] in a fixed order: the real runs first, then every injection on its runs."""
    spec = cfg["episodes"]
    by_name = monitor.cache["by_name"]
    runs = [by_name[n] for n in spec["runs"]] if "runs" in spec else [r for g in spec["groups"] for r in group_runs(monitor, g)]
    out = [(r, None) for r in runs]
    inj = cfg.get("injections") or {}
    if inj.get("list"):
        if "runs" in inj:
            base = [by_name[n] for n in inj["runs"]]
        else:   # the normal runs on the reporting layouts that did their task and that the gate admits untouched
            base = [r for r in group_runs(monitor, "normal") if r["check_passed"]]
        for one in inj["list"]:
            out += [(r, one) for r in base]
    return out


def run_episode(monitor, cfg, run, injection):
    step = int(cfg.get("decision_step", 0))
    ev = monitor.evidence_of(run, step)
    if injection:
        ev = inject(monitor, run, ev, injection, int(cfg.get("seed", 0)))
    d = decide(monitor, ev, cfg, injection)
    d["label"] = monitor.label_of(run)            # what happened afterwards; never an input of the gate
    d["suite"] = run["suite"]
    if "repair" in d["details"]:
        patched = monitor.cache["by_name"][d["details"]["repair"]["patched_run"]]
        d["details"]["repair"]["landing_of_saved_patched_run"] = patched["landing"]
        d["details"]["repair"]["layout"] = int(run["layout"])
    assert invariant_holds(d), f"gate invariant broken on {d['episode_id']}"
    return d


def run_all(monitor, cfg):
    return [run_episode(monitor, cfg, r, inj) for r, inj in list_episodes(monitor, cfg)]


def receipt_episodes(decisions, cfg, monitor):
    """The episodes a receipt lists in full: all of them, or (config evaluation.showcase) the episodes of the smoke config."""
    show = (cfg.get("evaluation") or {}).get("showcase")
    if not show:
        return decisions
    other = yaml.safe_load((ROOT / show).read_text())
    step = int(cfg.get("decision_step", 0))
    want = {r["name"] + f"@s{step}" + (f"+{inj['id']}" if inj else "") for r, inj in list_episodes(monitor, other)}
    picked = [d for d in decisions if d["episode_id"] in want]
    assert len(picked) == len(want), "a showcase episode is not among the episodes of this config"
    return picked


def trace_line(d):
    return {"episode_id": d["episode_id"], "run": d["run"], "step": d["step"], "injection": d["injection"],
            "outcome": d["outcome"], "reason": d["reason"],
            "checks": {r["checker_id"].split("/")[-1]: ("unavailable" if r["unavailable"] else ("pass" if r["passed"] else "fail"))
                       for r in d["checker_results"]},
            "numbers": {k: ({kk: (round(vv, 6) if isinstance(vv, float) else vv) for kk, vv in v.items() if kk != "prediction"} if isinstance(v, dict) else v)
                        for k, v in d["details"].items()},
            "label": d["label"]}


def write_trace(path, decisions, cfg, monitor):
    path = ROOT / path
    path.parent.mkdir(parents=True, exist_ok=True)
    head = {"trace_of": cfg["run_id"], "config": cfg["_path"], "config_sha256": cfg["_sha256"], "cache_sha256": monitor.cache["sha256"],
            "seed": int(cfg.get("seed", 0)), "episodes": len(decisions)}
    with open(path, "w") as f:
        f.write(json.dumps(head, sort_keys=True) + "\n")
        for d in decisions:
            f.write(json.dumps(trace_line(d), sort_keys=True) + "\n")
    return hashlib.sha256(path.read_bytes()).hexdigest()


def peak_memory_mb():
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return peak / (1024 * 1024) if sys.platform == "darwin" else peak / 1024      # macOS reports bytes, Linux kilobytes


def record_compute(path, run_id, cfg, monitor, seconds, extra=None):
    """Add or replace this run's row in compute.json."""
    path = ROOT / path
    path.parent.mkdir(parents=True, exist_ok=True)
    data = json.loads(path.read_text()) if path.exists() else {"assignment": "project", "runs": []}
    weights = sum(int(m[2].size + m[3].size) for m in monitor.typed_model.values())
    row = {"run_id": run_id, "device": "cpu", "cpu_threads": int(cfg.get("cpu_threads", 4)), "cpu_count_of_machine": os.cpu_count(),
           "wall_time_seconds": round(seconds, 3), "peak_memory_mb": round(peak_memory_mb(), 1),
           "trainable_parameters": weights, "gpu_used": False, "network_used": False,
           "python": platform.python_version(), "numpy": np.__version__, "platform": platform.platform()}
    row.update(extra or {})
    data["runs"] = [r for r in data["runs"] if r["run_id"] != run_id] + [row]
    path.write_text(json.dumps(data, indent=1) + "\n")
    return row


def count(decisions, key=lambda d: d["outcome"]):
    out = {}
    for d in decisions:
        out[key(d)] = out.get(key(d), 0) + 1
    return dict(sorted(out.items()))


__all__ = ["load_config", "set_threads", "build_monitor", "list_episodes", "run_episode", "run_all", "write_trace", "record_compute",
           "count", "checker", "group_runs", "trace_line", "peak_memory_mb", "time"]
