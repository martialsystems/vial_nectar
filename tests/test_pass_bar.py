# Copyright (c) 2026 Martial Systems LLC
from __future__ import annotations

from vial_nectar.config import RunConfig
from vial_nectar.metrics import evaluate_pass, first_times


def _row(t: int, **kw: object) -> dict:
    rec = {
        "t": t,
        "n": 200,
        "F": 0.10,
        "mean_L": 1.05,
        "max_L": 1.40,
        "p_reach": 0.6,
        "share_nectar": 0.8,
        "share_fruit": 0.0,
        "circuit": "stub",
        "extinct": False,
    }
    rec.update(kw)
    return rec


def test_pass_requires_held_length_and_f() -> None:
    cfg = RunConfig(generations=20, held_w=3, fruit_forever=False)
    recs = [_row(t) for t in range(0, 21)]
    recs[-1]["t"] = 20
    result = {
        "generations": recs,
        "extinct": False,
        "circuit": "stub",
        **first_times(recs, cfg),
    }
    ev = evaluate_pass(result, cfg)
    assert ev["pass"] is True
    assert result["t_held_length"] is not None


def test_fail_if_f_above_025_during_hold() -> None:
    cfg = RunConfig(generations=20, held_w=3)
    recs = [_row(t, F=0.40) for t in range(0, 21)]
    result = {
        "generations": recs,
        "extinct": False,
        "circuit": "stub",
        **first_times(recs, cfg),
    }
    ev = evaluate_pass(result, cfg)
    assert ev["pass"] is False
    assert "F_gt_0.25" in ev["reasons"]
    assert "no_held_length" in ev["reasons"]


def test_fail_if_never_clears() -> None:
    cfg = RunConfig(generations=20, held_w=3)
    recs = [_row(t, mean_L=0.30) for t in range(0, 21)]
    result = {
        "generations": recs,
        "extinct": False,
        "circuit": "stub",
        **first_times(recs, cfg),
    }
    ev = evaluate_pass(result, cfg)
    assert ev["pass"] is False
    assert "no_held_length" in ev["reasons"]
    assert "F_gt_0.25" not in ev["reasons"]


def test_circuit_mislabel_banned() -> None:
    cfg = RunConfig(generations=20, held_w=3)
    recs = [_row(t, circuit="connectome") for t in range(0, 21)]
    result = {
        "generations": recs,
        "extinct": False,
        "circuit": "connectome",
        **first_times(recs, cfg),
    }
    ev = evaluate_pass(result, cfg)
    assert ev["pass"] is False
    assert "circuit_mislabel" in ev["reasons"]
