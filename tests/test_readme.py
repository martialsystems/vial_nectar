# Copyright (c) 2026 Martial Systems LLC
from __future__ import annotations

from pathlib import Path

from vial_nectar import QUESTION

REPO = Path(__file__).resolve().parents[1]


def test_readme() -> None:
    text = (REPO / "README.md").read_text(encoding="utf-8")
    assert text.startswith("# vial_nectar\n")
    body = text.split("\n", 1)[1].lstrip()
    assert body.startswith(QUESTION)
    assert "What it is not" not in text
    assert "—" not in text
    assert "z_max=3.0" in text or "z_max=3.0" in (REPO / "LONG_ARM.md").read_text()
    assert "tube_depth=1.00" in text or "tube_depth=1.0" in text
    assert "circuit=stub" in text or "circuit is stub" in text
    assert "MN9+MN2+MN6+MN8" in text or "MN9+MN2" in text
    assert "e2e22b7" in text
    assert "0 of 3" in text
    assert "No." in text
    assert "circuit=stub" in text
    assert ".venv/bin/python -m pytest" in text
    assert "12835f747d6360781f3cc7f91f243178" in text
    assert "[Fly research index](" in text
    agents = (REPO / "AGENTS.md").read_text(encoding="utf-8")
    long_arm = (REPO / "LONG_ARM.md").read_text(encoding="utf-8")
    assert "—" not in agents
    assert "—" not in long_arm
    assert "Do not pin GraphForge" in agents
    assert "Schwarz 2017" in agents
    assert "MN9 alone" in agents
    assert (REPO / "LICENSE").is_file()
    assert QUESTION == (
        "In a closed arena of N=10,000 diploid flies, sexes split, pairing as fly_vial "
        "(k=3 assortative unless I say random), with fruit off and the only caloric "
        "reward a compound that exists only at the bottom of fixed long-neck nectaries, "
        "does mean proboscis length reach ≥ tube_depth and stay there with F ≤ 0.25 "
        "on ≥2/3 seeds?"
    )


def test_methods_card_and_citation() -> None:
    methods = (REPO / "METHODS.yaml").read_text(encoding="utf-8")
    assert "science_lock:" in methods
    assert "pre_specified: false" in methods
    assert "—" not in methods
    assert "What it is not" not in methods
    cite = (REPO / "CITATION.cff").read_text(encoding="utf-8")
    assert "cff-version: 1.2.0" in cite
    assert "Martial Systems LLC" in cite
