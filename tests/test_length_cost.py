# Copyright (c) 2026 Martial Systems LLC
from __future__ import annotations

import numpy as np

from vial_nectar.config import RunConfig
from vial_nectar.fitness import energy_channels, proboscis_length, trait_cost


def test_founders_cannot_clear_depth() -> None:
    cfg = RunConfig()
    z0 = np.zeros((1, 2), dtype=np.float64)
    L = float(proboscis_length(z0[:, 1], cfg)[0])
    assert L == cfg.L0
    assert L < cfg.tube_depth


def test_zmax_clears_and_overshoots() -> None:
    cfg = RunConfig()
    z = np.zeros((1, 2), dtype=np.float64)
    z[0, 1] = cfg.z_max
    L = float(proboscis_length(z[:, 1], cfg)[0])
    assert L == cfg.L0 + cfg.L_span
    assert L > cfg.tube_depth


def test_overhang_costs_more_than_clearing_length() -> None:
    cfg = RunConfig()
    z_clear = np.zeros((1, 2), dtype=np.float64)
    need = cfg.z_max * (cfg.tube_depth - cfg.L0) / cfg.L_span
    z_clear[0, 1] = need
    z_long = z_clear.copy()
    z_long[0, 1] = cfg.z_max
    L_c = proboscis_length(z_clear[:, 1], cfg)
    L_l = proboscis_length(z_long[:, 1], cfg)
    c_c = float(trait_cost(z_clear, L_c, cfg)[0])
    c_l = float(trait_cost(z_long, L_l, cfg)[0])
    assert c_l > c_c


def test_reach_pays_nectar() -> None:
    cfg = RunConfig()
    z = np.zeros((1, 2), dtype=np.float64)
    z[0, 1] = cfg.z_max
    e = energy_channels(z, 0.0, True, cfg)
    assert bool(e.reach[0]) is True
    assert float(e.nectar[0]) > 0.0
    assert float(e.attempt[0]) == 0.0
