# Copyright (c) 2026 Martial Systems LLC
"""Meters. Mean length vs tube_depth is the pass bar. F is measured, not forced."""

from __future__ import annotations

from typing import Any

import numpy as np

from vial_nectar.config import RunConfig
from vial_nectar.fitness import Phenotype
from vial_nectar.genome import FEMALE, MALE, QTL_AUTO, Pop
from vial_nectar.mating import Pairing
from vial_nectar.plants import tube_depth


def _py(x: Any) -> Any:
    if isinstance(x, (np.floating, np.integer)):
        return x.item()
    if isinstance(x, np.bool_):
        return bool(x)
    return x


def heterozygosity_qtl(pop: Pop) -> float:
    if pop.n == 0:
        return 0.0
    return float((pop.founder_qtl_auto[:, :, 0] != pop.founder_qtl_auto[:, :, 1]).mean())


def record_generation(
    pop: Pop,
    ph: Phenotype,
    pairing: Pairing | None,
    cfg: RunConfig,
    h0_qtl: float,
    n_eggs: int,
    n_viable: int,
) -> dict:
    n_f = int(np.sum(pop.sex == FEMALE)) if pop.n else 0
    n_m = int(np.sum(pop.sex == MALE)) if pop.n else 0
    h_qtl = heterozygosity_qtl(pop)
    f_t = 0.0 if h0_qtl <= 0 else 1.0 - (h_qtl / h0_qtl)
    qtl_mean: dict[str, float] = {}
    n_names = min(len(QTL_AUTO), ph.z.shape[1] if ph.z.ndim == 2 else 0)
    for i, name in enumerate(QTL_AUTO[:n_names]):
        col = ph.z[:, i] if pop.n else np.empty(0)
        qtl_mean[name] = float(col.mean()) if pop.n else 0.0
    rec = {
        "t": int(pop.t),
        "n": int(pop.n),
        "n_female": n_f,
        "n_male": n_m,
        "F": float(f_t),
        "tube_depth": tube_depth(cfg),
        "mean_L": float(ph.length.mean()) if pop.n else 0.0,
        "max_L": float(ph.length.max()) if pop.n else 0.0,
        "p_extend": float(np.mean(ph.extend)) if pop.n else 0.0,
        "p_reach": float(np.mean(ph.reach)) if pop.n else 0.0,
        "n_reachers": int(ph.n_reachers),
        "mean_w": float(ph.w.mean()) if pop.n else 0.0,
        "mean_survive": float(ph.survive.mean()) if pop.n else 0.0,
        "qtl_mean": qtl_mean,
        "mean_energy_fruit": float(ph.energy_fruit.mean()) if pop.n else 0.0,
        "mean_energy_nectar": float(ph.energy_nectar.mean()) if pop.n else 0.0,
        "mean_energy_attempt": float(ph.energy_attempt.mean()) if pop.n else 0.0,
        "mean_energy": float(ph.energy.mean()) if pop.n else 0.0,
        "mean_cost": float(ph.cost.mean()) if pop.n else 0.0,
        "share_fruit": float(ph.share_fruit.mean()) if pop.n else 0.0,
        "share_nectar": float(ph.share_nectar.mean()) if pop.n else 0.0,
        "circuit": str(ph.circuit),
        "accepted_pairs": 0 if pairing is None else int(pairing.n_accepted),
        "n_eggs": int(n_eggs),
        "n_viable": int(n_viable),
        "extinct": bool(pop.n == 0 or n_f == 0 or n_m == 0),
    }
    return {k: _py(v) if not isinstance(v, dict) else v for k, v in rec.items()}


def first_times(records: list[dict], cfg: RunConfig) -> dict:
    t_crash = t_min_n = None
    t_held_length = None
    t_length_cleared = None
    t_high_f_clear = None
    min_n = None
    hold_run = 0
    hold_start: int | None = None
    hold_f_ok = True
    w_hold = max(1, int(cfg.held_w))
    depth = float(cfg.tube_depth)
    f_max = float(cfg.f_max)
    for rec in records:
        t, n = int(rec["t"]), int(rec["n"])
        if t >= cfg.t_starve and not cfg.fruit_forever:
            if t_crash is None and n < 80:
                t_crash = t
            if n > 0 and (min_n is None or n < min_n):
                min_n, t_min_n = n, t
        mean_l = float(rec.get("mean_L", 0.0))
        f_t = float(rec.get("F", 0.0))
        if mean_l >= depth and n > 0:
            if t_length_cleared is None:
                t_length_cleared = t
            if hold_run == 0:
                hold_start = t
                hold_f_ok = True
            hold_run += 1
            if f_t > f_max:
                hold_f_ok = False
                if t_high_f_clear is None:
                    t_high_f_clear = t
            if t_held_length is None and hold_run >= w_hold and hold_f_ok:
                t_held_length = hold_start
        else:
            hold_run = 0
            hold_start = None
            hold_f_ok = True
    return {
        "t_crash": t_crash,
        "t_min_n": t_min_n,
        "min_n": min_n,
        "t_held_length": t_held_length,
        "t_length_cleared": t_length_cleared,
        "t_high_f_clear": t_high_f_clear,
    }


def evaluate_pass(result: dict, cfg: RunConfig) -> dict:
    recs = result["generations"]
    last = recs[-1]
    live = [r for r in recs if int(r["n"]) > 0]
    last_live = live[-1] if live else last
    t_end = int(last["t"])
    extinct = bool(result.get("extinct"))
    reasons: list[str] = []
    if extinct:
        reasons.append("extinct")
    if (not extinct) and t_end < int(cfg.generations):
        reasons.append("short_run")
    if result.get("t_held_length") is None:
        reasons.append("no_held_length")
    if result.get("t_length_cleared") is not None and result.get("t_held_length") is None:
        if result.get("t_high_f_clear") is not None:
            reasons.append("F_gt_0.25")
    mean_l = float(last_live.get("mean_L") or 0.0)
    if cfg.fruit_forever and mean_l >= float(cfg.tube_depth):
        reasons.append("fruit_forever_cleared")
    circuit = str(result.get("circuit") or last_live.get("circuit") or cfg.circuit)
    if circuit in {"connectome", "flywire", "malecns"}:
        reasons.append("circuit_mislabel")
    return {
        "pass": len(reasons) == 0 and not cfg.fruit_forever,
        "reasons": reasons,
        "t_end": t_end,
        "F_end": float(last_live.get("F") or 0.0),
        "mean_L_end": mean_l,
        "max_L_end": float(last_live.get("max_L") or 0.0),
        "p_reach_end": float(last_live.get("p_reach") or 0.0),
        "circuit": circuit,
    }
