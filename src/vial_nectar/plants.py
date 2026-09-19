# Copyright (c) 2026 Martial Systems LLC
"""Fixed long-neck nectaries. tube_depth does not evolve on this tree."""

from __future__ import annotations

from vial_nectar.config import RunConfig


def tube_depth(cfg: RunConfig) -> float:
    return float(cfg.tube_depth)


def crowd_frac(n_reachers: int, cfg: RunConfig) -> float:
    n_r = max(int(n_reachers), 0)
    if n_r <= 0:
        return 0.0
    return min(1.0, float(cfg.k_nectar) / float(n_r))
