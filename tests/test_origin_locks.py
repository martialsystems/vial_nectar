# Copyright (c) 2026 Martial Systems LLC
from __future__ import annotations

import json
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]


def _load(name: str) -> dict | None:
    path = REPO / "logs" / name
    if not path.is_file():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def test_knn_origin_shape() -> None:
    found = [_load(f"knn_2500_s{s}.json") for s in (1, 2, 3)]
    if any(r is None for r in found):
        pytest.skip("origin knn JSON not generated")
    readme = (REPO / "README.md").read_text(encoding="utf-8")
    n_pass = 0
    n_clear = 0
    for run in found:
        assert run is not None
        assert run["config"]["tube_depth"] == 1.0
        assert run["circuit"] == "stub"
        assert run["circuit"] != "connectome"
        last = run["generations"][-1]
        assert "mean_L" in last
        assert "F" in last
        if run["pass_eval"]["pass"]:
            n_pass += 1
        if run.get("t_length_cleared") is not None:
            n_clear += 1
    if n_pass >= 2:
        assert "Yes." in readme
    elif n_clear == 0:
        assert "No." in readme
    else:
        assert "Other." in readme
    assert "0 of 3" in readme or "1 of 3" in readme or "2 of 3" in readme or "3 of 3" in readme


def test_fruit_forever_origin() -> None:
    run = _load("fruit_forever_400_s1.json")
    if run is None:
        pytest.skip("fruit-forever JSON not generated")
    last = run["generations"][-1]
    assert int(last["t"]) == 400
    assert float(last["mean_L"]) < float(run["config"]["tube_depth"])
    assert run["extinct"] is False
    assert float(last["share_nectar"]) < 0.05
