"""Faults injected into the cached evidence on CPU. Every one is synthetic: the saved run is untouched, only the copy of
its decision-time evidence that the gate sees is changed. The real failure cases (another object asked for, the object
moved, an unknown word) are saved GPU runs and need no injection here.

kind                 what the gate sees                                                   condition
missing_probe        no probe prediction                                                  missing
nan_probe            probe prediction is not-a-number                                     corrupted
missing_plan         no typed plan                                                        missing
truncated_plan       the first 40 of the 56 typed numbers                                 corrupted
out_of_range_plan    one typed number replaced by 9999                                    corrupted
garbled_plan         one typed number replaced by text                                    corrupted
missing_scene        no instructed point                                                  missing
stale_plan           a well-formed plan typed for a different task of the same suite      adversarial / stale
probe_shift          Gaussian noise (sigma_m) added to the probe prediction               shifted
"""
from __future__ import annotations

import copy
import zlib

import numpy as np

KINDS = ("missing_probe", "nan_probe", "missing_plan", "truncated_plan", "out_of_range_plan", "garbled_plan", "missing_scene",
         "stale_plan", "probe_shift")


def rng_for(seed, run_name, injection_id):
    return np.random.default_rng([int(seed), zlib.crc32(run_name.encode()), zlib.crc32(injection_id.encode())])


def inject(monitor, run, ev, injection, seed):
    """A changed copy of the evidence. `injection` = {"id", "kind", ...parameters}."""
    ev = copy.deepcopy(ev)
    kind = injection["kind"]
    rng = rng_for(seed, run["name"], injection["id"])
    if kind == "missing_probe":
        ev["probe_prediction"] = None
    elif kind == "nan_probe":
        ev["probe_prediction"] = [float("nan")] * 3
    elif kind == "missing_plan":
        ev["plan_text"] = None
    elif kind == "truncated_plan":
        ev["plan_text"] = " ".join(ev["plan_text"].split()[:40])
    elif kind == "out_of_range_plan":
        parts = ev["plan_text"].split()
        parts[int(rng.integers(len(parts)))] = "9999"
        ev["plan_text"] = " ".join(parts)
    elif kind == "garbled_plan":
        parts = ev["plan_text"].split()
        parts[int(rng.integers(len(parts)))] = "x7"
        ev["plan_text"] = " ".join(parts)
    elif kind == "missing_scene":
        ev["instructed_point"] = None
    elif kind == "stale_plan":
        donors = [r for r in monitor.normal if r["suite"] == run["suite"] and int(r["task_id"]) != int(run["task_id"])
                  and int(r["layout"]) in monitor.build and r["plans"] and r["plans"][0]["valid"]]
        donor = donors[int(rng.integers(len(donors)))]
        ev["plan_text"] = donor["plans"][0]["text"]
        ev["stale_plan_from"] = donor["name"]
    elif kind == "probe_shift":
        ev["probe_prediction"] = [float(v) for v in np.asarray(ev["probe_prediction"], np.float64) + rng.normal(0.0, float(injection["sigma_m"]), 3)]
    else:
        raise ValueError(f"unknown injection kind {kind!r}")
    return ev
