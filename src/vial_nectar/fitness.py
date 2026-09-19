# Copyright (c) 2026 Martial Systems LLC
"""Nectar only if PER succeeds and length clears tube_depth. Failed reach is zero nectar."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from vial_nectar.circuits import extend_population
from vial_nectar.config import RunConfig
from vial_nectar.diet import fruit_available, nectaries_present, survive_params
from vial_nectar.genome import I_FRUIT, I_LENGTH, Pop, additive_z
from vial_nectar.plants import crowd_frac, tube_depth


def pos(x: np.ndarray) -> np.ndarray:
    return np.clip(x, 0.0, np.inf)


def logistic(energy: np.ndarray, thresh: float, steep: float) -> np.ndarray:
    x = np.clip(steep * (energy - thresh), -60.0, 60.0)
    return 1.0 / (1.0 + np.exp(-x))


def load_weights(load: np.ndarray, cfg: RunConfig) -> np.ndarray:
    if load.size == 0:
        return np.ones((0, load.shape[1] if load.ndim == 3 else 0), dtype=np.float64)
    hom = (load[:, :, 0] == 1) & (load[:, :, 1] == 1)
    w = np.ones(load.shape[:2], dtype=np.float64)
    n_let = int(cfg.n_lethal)
    w[:, :n_let] = np.where(hom[:, :n_let], 1.0 - cfg.s_let, 1.0)
    w[:, n_let:] = np.where(hom[:, n_let:], 1.0 - cfg.s_sub, 1.0)
    return w


def proboscis_length(z_length: np.ndarray, cfg: RunConfig) -> np.ndarray:
    return float(cfg.L0) + float(cfg.L_span) * pos(z_length) / float(cfg.z_max)


@dataclass
class Energy:
    fruit: np.ndarray
    nectar: np.ndarray
    attempt: np.ndarray
    residual: np.ndarray
    host: np.ndarray
    total: np.ndarray
    length: np.ndarray
    extend: np.ndarray
    reach: np.ndarray


@dataclass
class Phenotype:
    z: np.ndarray
    length: np.ndarray
    energy_fruit: np.ndarray
    energy_nectar: np.ndarray
    energy_attempt: np.ndarray
    energy: np.ndarray
    cost: np.ndarray
    v_load: np.ndarray
    survive: np.ndarray
    fertility: np.ndarray
    w: np.ndarray
    extend: np.ndarray
    reach: np.ndarray
    share_fruit: np.ndarray
    share_nectar: np.ndarray
    n_reachers: int
    circuit: str


def energy_channels(
    z: np.ndarray,
    fruit_avail: float,
    attractant: bool,
    cfg: RunConfig,
    crowd_n: int = 0,
) -> Energy:
    _ = crowd_n
    n = int(z.shape[0])
    length = proboscis_length(z[:, I_LENGTH], cfg)
    fruit = pos(z[:, I_FRUIT]) * float(fruit_avail)
    extend = extend_population(attractant, n, cfg)
    depth = tube_depth(cfg)
    reach = extend & (length >= depth)
    n_reachers = int(np.sum(reach))
    frac = crowd_frac(n_reachers, cfg) if n_reachers else 0.0
    nectar = np.where(reach, float(cfg.n0) * frac, 0.0)
    attempt = np.where(extend & ~reach, float(cfg.attempt_cost), 0.0)
    residual = np.full(n, float(cfg.residual) if attractant else 0.0, dtype=np.float64)
    host = nectar
    total = fruit + residual + host - attempt
    total = np.maximum(total, 0.0)
    return Energy(
        fruit=fruit,
        nectar=nectar,
        attempt=attempt,
        residual=residual,
        host=host,
        total=total,
        length=length,
        extend=extend,
        reach=reach,
    )


def trait_cost(z: np.ndarray, length: np.ndarray, cfg: RunConfig) -> np.ndarray:
    quad = float(cfg.c_quad) * np.square(pos(z)).sum(axis=1)
    maint = float(cfg.c_length) * length
    overhang = float(cfg.c_overhang) * np.maximum(length - tube_depth(cfg), 0.0)
    return quad + maint + overhang


def _shares(fruit: np.ndarray, nectar: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    total = fruit + nectar
    den = np.maximum(total, 1e-12)
    return fruit / den, nectar / den


def phenotype(pop: Pop, cfg: RunConfig, crowd_n: int | None = None) -> Phenotype:
    z = additive_z(pop)
    empty = np.empty(0, dtype=np.float64)
    if pop.n == 0:
        return Phenotype(
            z=z,
            length=empty,
            energy_fruit=empty,
            energy_nectar=empty,
            energy_attempt=empty,
            energy=empty,
            cost=empty,
            v_load=empty,
            survive=empty,
            fertility=empty,
            w=empty,
            extend=np.empty(0, dtype=bool),
            reach=np.empty(0, dtype=bool),
            share_fruit=empty,
            share_nectar=empty,
            n_reachers=0,
            circuit=str(cfg.circuit),
        )
    fruit_avail = fruit_available(pop.t, cfg)
    attractant = nectaries_present(pop.t, cfg)
    n_crowd = int(pop.n if crowd_n is None else crowd_n)
    e = energy_channels(z, fruit_avail, attractant, cfg, n_crowd)
    cost = trait_cost(z, e.length, cfg)
    v_load = load_weights(pop.load, cfg).prod(axis=1)
    steep, thresh = survive_params(pop.t, cfg)
    survive = logistic(e.total, thresh=thresh, steep=steep)
    fertility = pos(cfg.fert_a + cfg.fert_b * e.total - cfg.fert_d * cost) * v_load
    w = survive * fertility * np.exp(-cost) * v_load
    sf, sn = _shares(e.fruit, e.nectar)
    return Phenotype(
        z=z,
        length=e.length,
        energy_fruit=e.fruit,
        energy_nectar=e.nectar,
        energy_attempt=e.attempt,
        energy=e.total,
        cost=cost,
        v_load=v_load,
        survive=survive,
        fertility=fertility,
        w=w,
        extend=e.extend,
        reach=e.reach,
        share_fruit=sf,
        share_nectar=sn,
        n_reachers=int(np.sum(e.reach)),
        circuit=str(cfg.circuit),
    )


def clutch_sizes(fert_f: np.ndarray, fert_m: np.ndarray, cfg: RunConfig) -> np.ndarray:
    return np.maximum(0, np.rint(cfg.c0 * fert_f * fert_m)).astype(np.int32)
