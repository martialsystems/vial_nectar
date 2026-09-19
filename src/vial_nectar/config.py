# Copyright (c) 2026 Martial Systems LLC
"""Origin knobs. Kinship cap off. PER readout is MN9+MN2+MN6+MN8, not MN9 alone."""

from __future__ import annotations

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class RunConfig:
    n: int = 10000
    generations: int = 2500
    seed: int = 1
    t_starve: int = 5
    fruit_forever: bool = False
    p_female: float = 0.5
    sex_imbalance_max: int = 50
    k_a: int = 2
    n_load: int = 64
    n_lethal: int = 16
    s_let: float = 1.0
    s_sub: float = 0.25
    lambda_init: float = 4.0
    sigma_init: float = 0.08
    fruit_init: float = 1.15
    z_max: float = 3.0
    sigma_mu: float = 0.02
    p_rare: float = 0.004
    rare_mu: float = 0.18
    rare_sigma: float = 0.06
    u: float = 0.002
    mating_mode: str = "assortative_knn"
    k: int = 3
    m_max: int = 1
    arm: str = "knn"
    cap: str = "off"
    n_floor: int = 8
    n_ceiling: int = 12000
    fail_n_min: int = 8
    fail_viability: float = 0.08
    L0: float = 0.20
    L_span: float = 1.80
    tube_depth: float = 1.00
    n0: float = 1.20
    k_nectar: float = 4000.0
    residual: float = 0.20
    attempt_cost: float = 0.05
    c_quad: float = 0.010
    c_length: float = 0.15
    c_overhang: float = 0.40
    eps: float = 0.05
    c0: float = 8.0
    fert_a: float = 1.0
    fert_b: float = 0.35
    fert_d: float = 0.90
    survive_steep_fruit: float = 8.0
    survive_thresh_fruit: float = 0.40
    survive_steep_nectar: float = 8.0
    survive_thresh_nectar: float = 0.30
    circuit: str = "stub"
    hero_n: int = 0
    hero_n_max: int = 32
    mn_theta: float = 0.20
    held_w: int = 10
    f_max: float = 0.25
    circuit_label: str = "stub"

    def payload(self) -> dict:
        return asdict(self)

    def ceiling(self) -> int:
        if self.cap == "on":
            return int(self.n)
        return int(self.n_ceiling)
