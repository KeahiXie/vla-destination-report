"""Shared fixtures. Every test runs on CPU from the cache file only: no model, no simulator, no network."""
import socket

import pytest

from src.monitor import pipeline as P
from src.monitor.core import ROOT


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    """Any attempt to open a network connection fails the test."""
    def refuse(*args, **kwargs):
        raise AssertionError("a test tried to open a network connection")
    monkeypatch.setattr(socket.socket, "connect", refuse)
    monkeypatch.setattr(socket, "create_connection", refuse)


@pytest.fixture(scope="session")
def smoke_cfg():
    return P.load_config(ROOT / "config/smoke.yaml", "cpu")


@pytest.fixture(scope="session")
def cpu_cfg():
    return P.load_config(ROOT / "config/cpu.yaml", "cpu")


@pytest.fixture(scope="session")
def monitor(cpu_cfg):
    return P.build_monitor(cpu_cfg)


@pytest.fixture(scope="session")
def decisions(monitor, cpu_cfg):
    """Every episode of the CPU evaluation (583 saved runs and 11 injected faults on 178 of them)."""
    return P.run_all(monitor, cpu_cfg)


@pytest.fixture(scope="session")
def by_id(decisions):
    return {d["episode_id"]: d for d in decisions}
