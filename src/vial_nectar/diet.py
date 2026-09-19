# Copyright (c) 2026 Martial Systems LLC
"""Fruit, then long-neck nectaries. Compound absent from short sources."""

from __future__ import annotations

from vial_nectar.config import RunConfig

HOST_CHANNELS = ("nectar",)


def fruit_available(t: int, cfg: RunConfig) -> float:
    if cfg.fruit_forever:
        return 1.0
    return 1.0 if int(t) < int(cfg.t_starve) else 0.0


def nectaries_present(t: int, cfg: RunConfig) -> bool:
    if cfg.fruit_forever:
        return False
    return int(t) >= int(cfg.t_starve)


def survive_params(t: int, cfg: RunConfig) -> tuple[float, float]:
    if fruit_available(t, cfg) > 0.0:
        return float(cfg.survive_steep_fruit), float(cfg.survive_thresh_fruit)
    return float(cfg.survive_steep_nectar), float(cfg.survive_thresh_nectar)
