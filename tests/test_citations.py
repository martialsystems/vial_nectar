# Copyright (c) 2026 Martial Systems LLC
from __future__ import annotations

from vial_nectar.citations import (
    BERG_2026_APA,
    BERG_2026_DOI,
    DORKENWALD_2024_APA,
    DORKENWALD_2024_DOI,
    GORDON_SCOTT_2009_APA,
    GORDON_SCOTT_2009_DOI,
    SCHWARZ_2017_APA,
    SCHWARZ_2017_DOI,
)


def test_schwarz_apa_matches_elife_cite() -> None:
    assert SCHWARZ_2017_APA.startswith(
        "Schwarz, O., Bohra, A. A., Liu, X., Reichert, H., VijayRaghavan, K., & Pielage, J. (2017)."
    )
    assert "Motor control of Drosophila feeding behavior." in SCHWARZ_2017_APA
    assert "eLife, 6, e19892." in SCHWARZ_2017_APA
    assert f"https://doi.org/{SCHWARZ_2017_DOI}" in SCHWARZ_2017_APA
    assert "\u2013" not in SCHWARZ_2017_APA
    assert "\u2014" not in SCHWARZ_2017_APA


def test_gordon_scott_apa() -> None:
    assert GORDON_SCOTT_2009_APA.startswith("Gordon, M. D., & Scott, K. (2009).")
    assert "Motor control in a Drosophila taste circuit." in GORDON_SCOTT_2009_APA
    assert "Neuron, 61(3), 373-384." in GORDON_SCOTT_2009_APA
    assert f"https://doi.org/{GORDON_SCOTT_2009_DOI}" in GORDON_SCOTT_2009_APA
    assert "\u2013" not in GORDON_SCOTT_2009_APA
    assert "\u2014" not in GORDON_SCOTT_2009_APA


def test_fly_connectome_apa() -> None:
    assert "10.1038/s41586-024-07558-y" in DORKENWALD_2024_APA
    assert DORKENWALD_2024_DOI in DORKENWALD_2024_APA
    assert "10.1016/j.cell.2026.08.015" in BERG_2026_APA
    assert BERG_2026_DOI in BERG_2026_APA
    assert "166,700" not in BERG_2026_APA
    assert "\u2013" not in DORKENWALD_2024_APA + BERG_2026_APA
    assert "\u2014" not in DORKENWALD_2024_APA + BERG_2026_APA
