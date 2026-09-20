# Copyright (c) 2026 Martial Systems LLC
from __future__ import annotations

from pathlib import Path

from vial_nectar.citations import GORDON_SCOTT_2009_APA, SCHWARZ_2017_APA

REPO = Path(__file__).resolve().parents[1]


def test_findings_pdf_apa() -> None:
    import pypdfium2 as pdfium

    from scripts.build_findings_pdf import build

    path = build()
    assert path.is_file() and path.stat().st_size > 1000
    pdf = pdfium.PdfDocument(str(path))
    text = "\n".join(pdf[i].get_textpage().get_text_bounded() for i in range(len(pdf)))
    assert "Working paper" in text
    assert "Revisions" in text
    assert "2026-09-18" in text
    assert "circuit=stub" in text or "circuit=stub" in text.replace("\n", "")
    assert "MN9" in text and "MN2" in text and "MN6" in text and "MN8" in text
    assert "MN9 alone" in text
    assert "What it is not" not in text
    assert "\u2014" not in text
    assert "\u2013" not in text
    assert SCHWARZ_2017_APA.split("https://")[0].strip()[:40] in text.replace("\n", " ")
    assert "10.7554/eLife.19892" in text
    assert "10.1016/j.neuron.2008.12.033" in text
    assert "10.1038/s41586-024-07558-y" in text
    assert "10.1016/j.cell.2026.08.015" in text
    assert "2026-09-20" in text
    assert "No AI tool is an author" in text
    assert "10.5281" not in text
    assert "afb7704" in text
    assert "swh:1:snp:02586f7ce7a7c59872237657dd3c1831da135930" in text
    assert "Schwarz, O., Bohra, A. A., Liu, X., Reichert, H., VijayRaghavan, K.," in text.replace("\n", " ")
    assert "Gordon, M. D., & Scott, K. (2009)" in text.replace("\n", " ")
    assert "e2e22b7" in text
    assert GORDON_SCOTT_2009_APA.split("https://")[0][:20] in text.replace("\n", " ")
    assert "References" in text
    assert "not a live product" in text.lower() or "Not a live product" in text
