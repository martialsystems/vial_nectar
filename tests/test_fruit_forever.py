# Copyright (c) 2026 Martial Systems LLC
from __future__ import annotations

from vial_nectar.config import RunConfig
from vial_nectar.population import run_generations


def test_fruit_forever_no_nectar() -> None:
    cfg = RunConfig(
        n=60,
        generations=30,
        seed=1,
        fruit_forever=True,
        t_starve=5,
    )
    run = run_generations(cfg)
    gens = run["generations"]
    assert max(float(g["share_nectar"]) for g in gens) < 0.05
    last = gens[-1]
    assert float(last["mean_energy_fruit"]) > float(last["mean_energy_nectar"])
    assert float(last["mean_L"]) < cfg.tube_depth
    assert run["pass_eval"]["pass"] is False
