# Copyright (c) 2026 Martial Systems LLC
"""k=3 assortative pairing as fly_vial. No kinship cap."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from vial_nectar.config import RunConfig
from vial_nectar.diet import fruit_available
from vial_nectar.fitness import Phenotype
from vial_nectar.genome import FEMALE, MALE, S_POST_STARVE, S_PRE_STARVE, Pop


@dataclass
class Pairing:
    female_idx: np.ndarray
    male_idx: np.ndarray
    distance: np.ndarray
    n_failed_match: int
    n_accepted: int
    n_cap_fallback: int = 0


def mating_indices(t: int, cfg: RunConfig) -> tuple[int, ...]:
    if fruit_available(t, cfg) > 0.0:
        return S_PRE_STARVE
    return S_POST_STARVE


def mating_traits(ph: Phenotype, t: int, cfg: RunConfig) -> np.ndarray:
    cols = list(mating_indices(t, cfg))
    if ph.z.size == 0:
        return np.empty((0, len(cols)), dtype=np.float64)
    return ph.z[:, cols]


def freeze_sigma0(traits: np.ndarray, cfg: RunConfig) -> np.ndarray:
    floor = max(float(cfg.sigma_init), 1e-6)
    n_col = int(traits.shape[1]) if traits.ndim == 2 else 1
    if traits.ndim != 2 or traits.shape[0] <= 1:
        return np.full(n_col, floor, dtype=np.float64)
    sd = traits.std(axis=0, ddof=1)
    return np.where(sd <= 1e-12, floor, sd).astype(np.float64)


def pairwise_fm_distance(z_f: np.ndarray, z_m: np.ndarray, sigma0: np.ndarray) -> np.ndarray:
    delta = (z_f[:, None, :] - z_m[None, :, :]) / sigma0[None, None, :]
    return np.sqrt(np.square(delta).sum(axis=2))


def _empty_pair(n_fail: int) -> Pairing:
    return Pairing(
        female_idx=np.empty(0, dtype=np.int64),
        male_idx=np.empty(0, dtype=np.int64),
        distance=np.empty(0, dtype=np.float64),
        n_failed_match=int(n_fail),
        n_accepted=0,
    )


def _knn_1d(
    z_f: np.ndarray,
    z_m: np.ndarray,
    remaining: np.ndarray,
    order: np.ndarray,
    k: int,
    sigma: float,
) -> tuple[list[int], list[int], list[float], int]:
    """k nearest males on a scalar trait. Sort males, walk out from insertion point."""
    m_order = np.argsort(z_m, kind="mergesort")
    z_sorted = z_m[m_order]
    chosen_f: list[int] = []
    chosen_m: list[int] = []
    chosen_d: list[float] = []
    n_fail = 0
    k_eff = max(1, int(k))
    for local_f in order:
        x = float(z_f[local_f])
        pos = int(np.searchsorted(z_sorted, x))
        lo = pos - 1
        hi = pos
        cands: list[int] = []
        dists: list[float] = []
        n_m = int(z_sorted.size)
        while len(cands) < k_eff and (lo >= 0 or hi < n_m):
            take_lo = lo >= 0 and (hi >= n_m or abs(z_sorted[lo] - x) <= abs(z_sorted[hi] - x))
            j = lo if take_lo else hi
            if take_lo:
                lo -= 1
            else:
                hi += 1
            local_m = int(m_order[j])
            if remaining[local_m] <= 0:
                continue
            cands.append(local_m)
            dists.append(abs(z_m[local_m] - x) / sigma)
        if not cands:
            n_fail += 1
            continue
        pick_i = int(np.argmin(np.asarray(dists)))
        pick = cands[pick_i]
        chosen_f.append(int(local_f))
        chosen_m.append(pick)
        chosen_d.append(float(dists[pick_i]))
        remaining[pick] -= 1
    return chosen_f, chosen_m, chosen_d, n_fail


def pair(
    pop: Pop,
    ph: Phenotype,
    cfg: RunConfig,
    rng: np.random.Generator,
    sigma0: np.ndarray,
) -> Pairing:
    f_idx = np.flatnonzero(pop.sex == FEMALE)
    m_idx = np.flatnonzero(pop.sex == MALE)
    if f_idx.size == 0 or m_idx.size == 0:
        return _empty_pair(int(f_idx.size))
    z = mating_traits(ph, pop.t, cfg)
    remaining = np.full(m_idx.size, int(cfg.m_max), dtype=np.int32)
    order = rng.permutation(f_idx.size)
    knn_mode = cfg.mating_mode != "random"
    chosen_f: list[int] = []
    chosen_m: list[int] = []
    chosen_d: list[float] = []
    n_fail = 0
    if knn_mode and z.shape[1] == 1:
        sigma = float(sigma0[0]) if sigma0.size else max(float(cfg.sigma_init), 1e-6)
        loc_f, loc_m, dists, n_fail = _knn_1d(
            z[f_idx, 0], z[m_idx, 0], remaining, order, int(cfg.k), sigma
        )
        chosen_f = [int(f_idx[i]) for i in loc_f]
        chosen_m = [int(m_idx[i]) for i in loc_m]
        chosen_d = dists
    elif knn_mode:
        dist = pairwise_fm_distance(z[f_idx], z[m_idx], sigma0)
        k_eff = min(int(cfg.k), int(m_idx.size))
        knn = np.argpartition(dist, kth=k_eff - 1, axis=1)[:, :k_eff]
        for local_f in order:
            cands = knn[local_f]
            legal = cands[remaining[cands] > 0]
            if legal.size == 0:
                n_fail += 1
                continue
            pick = int(legal[np.argmin(dist[local_f, legal])])
            chosen_f.append(int(f_idx[local_f]))
            chosen_m.append(int(m_idx[pick]))
            chosen_d.append(float(dist[local_f, pick]))
            remaining[pick] -= 1
    else:
        for local_f in order:
            cap = remaining > 0
            if not np.any(cap):
                n_fail += 1
                continue
            pick = int(rng.choice(np.flatnonzero(cap)))
            chosen_f.append(int(f_idx[local_f]))
            chosen_m.append(int(m_idx[pick]))
            d = 0.0
            if z.shape[1]:
                delta = (z[f_idx[local_f]] - z[m_idx[pick]]) / sigma0
                d = float(np.sqrt(np.square(delta).sum()))
            chosen_d.append(d)
            remaining[pick] -= 1
    if not chosen_f:
        return _empty_pair(n_fail)
    return Pairing(
        female_idx=np.asarray(chosen_f, dtype=np.int64),
        male_idx=np.asarray(chosen_m, dtype=np.int64),
        distance=np.asarray(chosen_d, dtype=np.float64),
        n_failed_match=n_fail,
        n_accepted=len(chosen_f),
    )
