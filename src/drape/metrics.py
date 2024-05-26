from __future__ import annotations
from collections import defaultdict
import time
from typing import Dict, List


class Metrics:
    def __init__(self):
        self.counters = defaultdict(int)
        self.timings = defaultdict(list)

    def inc(self, name: str, by: int = 1):
        self.counters[name] += by

    def timing(self, name: str):
        return _Timer(self, name)

    def snapshot(self) -> dict:
        out = {"counters": dict(self.counters), "timings": {}}
        for k, v in self.timings.items():
            out["timings"][k] = {"count": len(v), "avg_ms": sum(v) / len(v) if v else 0}
        return out


class _Timer:
    def __init__(self, m: Metrics, name: str):
        self.m = m
        self.name = name

    def __enter__(self):
        self.t0 = time.perf_counter()
        return self

    def __exit__(self, *a):
        self.m.timings[self.name].append((time.perf_counter() - self.t0) * 1000)


metrics = Metrics()
