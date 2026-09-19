# Copyright (c) 2026 Martial Systems LLC
from __future__ import annotations

from vial_nectar.citations import (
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
