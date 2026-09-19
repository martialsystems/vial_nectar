# Copyright (c) 2026 Martial Systems LLC
from __future__ import annotations

from pathlib import Path

import numpy as np

from vial_nectar.config import RunConfig
from vial_nectar.diet import HOST_CHANNELS
from vial_nectar.fitness import energy_channels
from vial_nectar.genome import QTL_AUTO, S_POST_STARVE
from vial_nectar.mating import mating_indices
from vial_nectar.population import run_generations

REPO = Path(__file__).resolve().parents[1]


def test_five_laws_defaults() -> None:
    cfg = RunConfig()
    assert cfg.n == 10000
    assert cfg.generations == 2500
    assert cfg.t_starve == 5
    assert cfg.z_max == 3.0
    assert cfg.tube_depth == 1.0
    assert cfg.circuit == "stub"
    assert cfg.k == 3
    assert QTL_AUTO == ("fruit_use", "proboscis_length")
    names = " ".join(QTL_AUTO)
    assert "pierce" not in names
    assert "rasp" not in names
    assert "saliva" not in names
    assert HOST_CHANNELS == ("nectar",)
    assert S_POST_STARVE == (1,)
    assert mating_indices(cfg.t_starve, cfg) == S_POST_STARVE


def test_law1_never_invents_flies() -> None:
    cfg = RunConfig(
        n=40,
        generations=8,
        seed=7,
        t_starve=2,
        n_ceiling=4000,
        fail_n_min=1,
        fail_viability=0.0,
    )
    result = run_generations(cfg)
    for g in result["generations"]:
        if g["t"] > 0:
            assert g["n"] <= g["n_viable"]
            assert g["n_viable"] <= g["n_eggs"]


def test_no_graphforge() -> None:
    assert not (REPO / "engine_pin.json").exists()
    assert not (REPO / "product_laws.py").exists()
    agents = (REPO / "AGENTS.md").read_text(encoding="utf-8")
    assert "Do not pin GraphForge" in agents
    long_arm = (REPO / "LONG_ARM.md").read_text(encoding="utf-8")
    assert "Curiosity is not a transition." in long_arm
    assert "next legal node" in long_arm.lower()


def test_no_connectome_files() -> None:
    for path in REPO.rglob("*"):
        if any(part in {".venv", "__pycache__", ".git"} for part in path.parts):
            continue
        name = path.name.lower()
        assert "flywire" not in name
        assert "malecns" not in name
        if path.suffix.lower() in {".h5", ".hdf5"}:
            raise AssertionError(path)


def test_no_short_flower_channel() -> None:
    text = ""
    for p in (REPO / "src" / "vial_nectar").glob("*.py"):
        text += p.read_text(encoding="utf-8")
    assert "short_flower" not in text
    assert "short-flower" not in text


def test_failed_reach_zero_nectar() -> None:
    cfg = RunConfig()
    z = np.zeros((1, 2), dtype=np.float64)
    z[0, 1] = 0.0
    e = energy_channels(z, 0.0, True, cfg)
    assert float(e.length[0]) < cfg.tube_depth
    assert bool(e.extend[0]) is True
    assert bool(e.reach[0]) is False
    assert float(e.nectar[0]) == 0.0
    assert float(e.attempt[0]) == cfg.attempt_cost
