# Copyright (c) 2026 Martial Systems LLC
"""Frozen sugar-GRN to PER motor set. Schwarz 2017: MN9+MN2+MN6+MN8, not MN9 alone.

Default overnight path is circuit=stub. Do not call the stub the connectome.
Weights do not evolve. Length is the evolving trait.

Schwarz O, Bohra AA, Liu X, Reichert H, VijayRaghavan K, Pielage J.
Motor control of Drosophila feeding behavior. eLife 2017;6:e19892.
PER sequence: MN9 rostrum lift, MN2 haustellum extend, MN6 labella extend,
MN8 labella spread. MN1 retracts; it is not required for reach success.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from vial_nectar.config import RunConfig

SUGAR_GRN = ("Gr5a", "LB3b", "PhG1a")
PER_REQUIRED = ("MN9", "MN2", "MN6", "MN8")
CELLS = SUGAR_GRN + PER_REQUIRED
I_GR5A, I_LB3B, I_PHG1A, I_MN9, I_MN2, I_MN6, I_MN8 = range(7)
MN_IDX = (I_MN9, I_MN2, I_MN6, I_MN8)

# Frozen GRN drive onto PER motors. Not evolved. Not FlyWire weights.
_W_MN_FROM_GRN = np.array(
    [
        [1.00, 0.80, 0.70],
        [1.00, 0.80, 0.70],
        [0.90, 0.75, 0.65],
        [0.85, 0.70, 0.60],
    ],
    dtype=np.float64,
)
_GRN_ATTRACTANT = np.array([1.00, 0.80, 0.70], dtype=np.float64)
STUB_MN_RATES = np.array([0.85, 0.85, 0.80, 0.70], dtype=np.float64)


@dataclass(frozen=True)
class PerRates:
    Gr5a: float
    LB3b: float
    PhG1a: float
    MN9: float
    MN2: float
    MN6: float
    MN8: float
    extend: bool
    label: str


def per_success(mn_rates: np.ndarray, theta: float) -> bool:
    """Reach succeeds only if MN9, MN2, MN6, and MN8 are all above theta."""
    r = np.asarray(mn_rates, dtype=np.float64).reshape(-1)
    if r.size != 4:
        raise ValueError("PER motor rates must be MN9, MN2, MN6, MN8")
    return bool(np.all(r > float(theta)))


def stub_rates(attractant: bool, *, ablate: str | None = None) -> np.ndarray:
    """Closed-form PER rates. Attractant on drives the full motor set.

    ablate: name of one required MN to zero. MN9-only (no ablate of others,
    but only MN9 set) is the explicit mn9_only helper.
    """
    if not attractant:
        return np.zeros(4, dtype=np.float64)
    rates = STUB_MN_RATES.copy()
    if ablate is not None:
        name = str(ablate)
        if name not in PER_REQUIRED:
            raise ValueError(name)
        rates[PER_REQUIRED.index(name)] = 0.0
    return rates


def mn9_only_rates(attractant: bool) -> np.ndarray:
    """MN9 driven, MN2/MN6/MN8 silent. Must not count as PER success."""
    rates = np.zeros(4, dtype=np.float64)
    if attractant:
        rates[0] = float(STUB_MN_RATES[0])
    return rates


def hero_rates(
    attractant: bool,
    rng: np.random.Generator,
    *,
    ablate: str | None = None,
    steps: int = 50,
    tau: float = 5.0,
) -> np.ndarray:
    """Tiny frozen LIF on the sugar GRN plus PER motor set. Hero subset only."""
    n = len(CELLS)
    v = np.zeros(n, dtype=np.float64)
    spikes = np.zeros(n, dtype=np.int32)
    fired = np.zeros(n, dtype=np.float64)
    i_ext = np.zeros(n, dtype=np.float64)
    if attractant:
        i_ext[:3] = _GRN_ATTRACTANT
    w = np.zeros((n, n), dtype=np.float64)
    w[3:, :3] = _W_MN_FROM_GRN
    if ablate is not None:
        name = str(ablate)
        if name not in PER_REQUIRED:
            raise ValueError(name)
        w[PER_REQUIRED.index(name) + 3, :] = 0.0
        i_ext[PER_REQUIRED.index(name) + 3] = 0.0
    for _ in range(int(steps)):
        drive = w @ fired + i_ext
        v = v + (-v / float(tau) + drive)
        fire = v >= 1.0
        spikes += fire.astype(np.int32)
        fired = fire.astype(np.float64)
        v = np.where(fire, 0.0, v)
    return spikes[list(MN_IDX)].astype(np.float64) / float(steps)


def read_per(
    attractant: bool,
    cfg: RunConfig,
    rng: np.random.Generator | None = None,
    *,
    ablate: str | None = None,
    mn9_only: bool = False,
) -> PerRates:
    label = str(cfg.circuit)
    if mn9_only:
        mn = mn9_only_rates(attractant)
        label = "mn9_only"
    elif cfg.circuit == "hero":
        rng = rng or np.random.default_rng(0)
        mn = hero_rates(attractant, rng, ablate=ablate)
        label = "hero"
    else:
        mn = stub_rates(attractant, ablate=ablate)
        label = "stub"
    grn = _GRN_ATTRACTANT if attractant else np.zeros(3, dtype=np.float64)
    ext = per_success(mn, cfg.mn_theta)
    return PerRates(
        Gr5a=float(grn[0]),
        LB3b=float(grn[1]),
        PhG1a=float(grn[2]),
        MN9=float(mn[0]),
        MN2=float(mn[1]),
        MN6=float(mn[2]),
        MN8=float(mn[3]),
        extend=ext,
        label=label,
    )


def extend_population(attractant: bool, n: int, cfg: RunConfig) -> np.ndarray:
    """Shared frozen circuit for the whole census. Not 10k brains."""
    if n <= 0:
        return np.empty(0, dtype=bool)
    per = read_per(attractant, cfg)
    return np.full(n, per.extend, dtype=bool)
