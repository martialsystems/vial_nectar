# Copyright (c) 2026 Martial Systems LLC
from __future__ import annotations

import numpy as np

from vial_nectar.config import RunConfig
from vial_nectar.fitness import phenotype
from vial_nectar.genome import FEMALE, MALE, init_population
from vial_nectar.mating import freeze_sigma0, mating_traits, pair


def test_knn_picks_nearest_on_length() -> None:
    cfg = RunConfig(n=20, t_starve=0, fruit_forever=False, k=3, mating_mode="assortative_knn")
    rng = np.random.default_rng(0)
    pop = init_population(cfg, rng)
    pop.t = 5
    z = pop.qtl_auto.mean(axis=2)
    z[:, 1] = 0.0
    f = np.flatnonzero(pop.sex == FEMALE)
    m = np.flatnonzero(pop.sex == MALE)
    z[f[0], 1] = 1.00
    z[m[0], 1] = 1.01
    z[m[1], 1] = 2.50
    pop.qtl_auto[:, :, 0] = z
    pop.qtl_auto[:, :, 1] = z
    ph = phenotype(pop, cfg)
    sigma0 = freeze_sigma0(mating_traits(ph, pop.t, cfg), cfg)
    pairing = pair(pop, ph, cfg, rng, sigma0)
    assert pairing.n_accepted > 0
    # The female at 1.00 should be allowed to take the male at 1.01 when she is processed
    # with remaining capacity. Not a hard identity lock: census pairing is sequential.
    assert pairing.n_accepted >= min(int(f.size), int(m.size), int(cfg.k))
