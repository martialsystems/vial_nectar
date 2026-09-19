# Copyright (c) 2026 Martial Systems LLC
"""PER success is MN9+MN2+MN6+MN8 (Schwarz 2017). MN9 alone fails."""

from __future__ import annotations

import numpy as np

from vial_nectar.circuits import (
    PER_REQUIRED,
    hero_rates,
    mn9_only_rates,
    per_success,
    read_per,
    stub_rates,
)
from vial_nectar.config import RunConfig


def test_required_motors() -> None:
    assert PER_REQUIRED == ("MN9", "MN2", "MN6", "MN8")


def test_mn9_alone_is_not_success() -> None:
    cfg = RunConfig()
    rates = mn9_only_rates(True)
    assert float(rates[0]) > cfg.mn_theta
    assert float(rates[1]) == 0.0
    assert per_success(rates, cfg.mn_theta) is False
    per = read_per(True, cfg, mn9_only=True)
    assert per.extend is False
    assert per.label == "mn9_only"


def test_stub_full_set_extends() -> None:
    cfg = RunConfig()
    per = read_per(True, cfg)
    assert per.label == "stub"
    assert per.extend is True
    assert per.MN9 > cfg.mn_theta
    assert per.MN2 > cfg.mn_theta
    assert per.MN6 > cfg.mn_theta
    assert per.MN8 > cfg.mn_theta


def test_no_attractant_no_extend() -> None:
    cfg = RunConfig()
    per = read_per(False, cfg)
    assert per.extend is False
    assert per.MN9 == 0.0


def test_ablate_each_required_motor() -> None:
    cfg = RunConfig()
    for name in PER_REQUIRED:
        per = read_per(True, cfg, ablate=name)
        assert per.extend is False, name


def test_hero_agrees_on_attractant_on_off() -> None:
    cfg = RunConfig(circuit="hero")
    rng = np.random.default_rng(0)
    on = read_per(True, cfg, rng)
    off = read_per(False, cfg, rng)
    assert on.extend is True
    assert off.extend is False
    rates = hero_rates(True, rng, ablate="MN9")
    assert per_success(rates, cfg.mn_theta) is False


def test_stub_ablate_mn2() -> None:
    rates = stub_rates(True, ablate="MN2")
    assert per_success(rates, 0.20) is False
    assert float(rates[0]) > 0.20
