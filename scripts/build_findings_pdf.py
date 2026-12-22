#!/usr/bin/env python3
# Copyright (c) 2026 Martial Systems LLC
"""Findings PDF. APA 7 references verified against publisher pages 2026-09-18."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from vial_nectar import QUESTION  # noqa: E402
from vial_nectar.citations import (  # noqa: E402
    BERG_2026_APA,
    DORKENWALD_2024_APA,
    GORDON_SCOTT_2009_APA,
    SCHWARZ_2017_APA,
)

OUT = ROOT / "docs" / "vial-nectar-findings.pdf"
DATE = "2026-09-18"
TITLE = "Long-neck nectar in a closed vial: does mean proboscis length clear tube depth with F at or below 0.25?"


def _styles() -> dict:
    base = getSampleStyleSheet()
    s = {
        "title": ParagraphStyle(
            "T",
            parent=base["Normal"],
            fontName="Times-Bold",
            fontSize=13,
            leading=16,
            alignment=TA_CENTER,
            spaceAfter=8,
        ),
        "meta": ParagraphStyle(
            "M",
            parent=base["Normal"],
            fontName="Times-Roman",
            fontSize=10,
            leading=13,
            alignment=TA_CENTER,
            spaceAfter=4,
        ),
        "h": ParagraphStyle(
            "H",
            parent=base["Normal"],
            fontName="Times-Bold",
            fontSize=11,
            leading=14,
            spaceBefore=12,
            spaceAfter=6,
        ),
        "body": ParagraphStyle(
            "B",
            parent=base["Normal"],
            fontName="Times-Roman",
            fontSize=10,
            leading=13,
            alignment=TA_LEFT,
            spaceAfter=7,
        ),
        "ref": ParagraphStyle(
            "R",
            parent=base["Normal"],
            fontName="Times-Roman",
            fontSize=10,
            leading=13,
            alignment=TA_LEFT,
            leftIndent=18,
            firstLineIndent=-18,
            spaceAfter=8,
        ),
        "cell": ParagraphStyle(
            "C",
            parent=base["Normal"],
            fontName="Times-Roman",
            fontSize=8,
            leading=10,
            alignment=TA_LEFT,
        ),
        "cellb": ParagraphStyle(
            "Cb",
            parent=base["Normal"],
            fontName="Times-Bold",
            fontSize=8,
            leading=10,
            alignment=TA_LEFT,
        ),
    }
    return s


def _page(canvas, doc) -> None:
    canvas.saveState()
    width, _ = letter
    y = 0.42 * inch
    canvas.setStrokeColor(colors.HexColor("#cccccc"))
    canvas.setLineWidth(0.4)
    canvas.line(0.7 * inch, y + 10, width - 0.7 * inch, y + 10)
    canvas.setFillColor(colors.HexColor("#666666"))
    canvas.setFont("Times-Roman", 8)
    canvas.drawString(0.7 * inch, y, "Martial Systems LLC")
    canvas.drawCentredString(width / 2.0, y, "Copyright (c) 2026 Martial Systems LLC. MITNC-1.0.")
    canvas.drawRightString(width - 0.7 * inch, y, str(doc.page))
    canvas.restoreState()


def _load(name: str) -> dict | None:
    path = ROOT / "logs" / name
    if not path.is_file():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def _last_live(run: dict) -> dict:
    live = [g for g in run["generations"] if int(g["n"]) > 0]
    return live[-1] if live else run["generations"][-1]


def _finding_block(s: dict) -> list:
    knn = [_load(f"knn_2500_s{i}.json") for i in (1, 2, 3)]
    if any(r is None for r in knn):
        return [
            Paragraph("Finding (2026-09-18)", s["h"]),
            Paragraph(
                "Origin not locked. LONG_ARM.md state is origin. The table below is empty "
                "until logs/knn_2500_s{1,2,3}.json exist. Circuit default is stub, labeled stub.",
                s["body"],
            ),
        ]
    n_pass = sum(1 for r in knn if r and r["pass_eval"]["pass"])
    n_clear = sum(1 for r in knn if r and r.get("t_length_cleared") is not None)
    if n_pass >= 2:
        word = "Yes"
    elif n_clear == 0:
        word = "No"
    else:
        word = "Other"
    bits = []
    for i, run in enumerate(knn, start=1):
        assert run is not None
        last = _last_live(run)
        bits.append(
            f"seed {i}: last live t={last['t']}, n={last['n']}, mean L={last['mean_L']:.4f}, "
            f"max L={last['max_L']:.4f}, F={last['F']:.3f}, p_reach={last['p_reach']:.3f}, "
            f"extinct={run['extinct']}, pass={run['pass_eval']['pass']}, "
            f"reasons={','.join(run['pass_eval']['reasons']) or 'none'}."
        )
    sha = "afb7704"
    return [
        Paragraph("Finding (2026-09-18)", s["h"]),
        Paragraph(
            f"{word}. {n_pass} of 3 k-NN seeds PASS. {n_clear} of 3 cleared mean L to tube_depth "
            f"at least once. circuit=stub. Science lock {sha}. { ' '.join(bits) }",
            s["body"],
        ),
    ]


def _origin_table(s: dict):
    knn = [_load(f"knn_2500_s{i}.json") for i in (1, 2, 3)]
    rnd = [_load(f"random_2500_s{i}.json") for i in (1, 2, 3)]
    ff = _load("fruit_forever_400_s1.json")
    rows = [
        [
            Paragraph("<b>seed</b>", s["cellb"]),
            Paragraph("<b>mate</b>", s["cellb"]),
            Paragraph("<b>t</b>", s["cellb"]),
            Paragraph("<b>n</b>", s["cellb"]),
            Paragraph("<b>mean L</b>", s["cellb"]),
            Paragraph("<b>F</b>", s["cellb"]),
            Paragraph("<b>p_reach</b>", s["cellb"]),
            Paragraph("<b>extinct</b>", s["cellb"]),
        ]
    ]
    packed = [("knn", knn), ("random", rnd)]
    for mate, runs in packed:
        for i, run in enumerate(runs, start=1):
            if run is None:
                continue
            last = _last_live(run)
            rows.append(
                [
                    Paragraph(str(i), s["cell"]),
                    Paragraph(mate, s["cell"]),
                    Paragraph(str(last["t"]), s["cell"]),
                    Paragraph(f"{int(last['n']):,}", s["cell"]),
                    Paragraph(f"{float(last['mean_L']):.3f}", s["cell"]),
                    Paragraph(f"{float(last['F']):.3f}", s["cell"]),
                    Paragraph(f"{float(last['p_reach']):.3f}", s["cell"]),
                    Paragraph("yes" if run["extinct"] else "no", s["cell"]),
                ]
            )
    if ff is not None:
        last = _last_live(ff)
        rows.append(
            [
                Paragraph("1", s["cell"]),
                Paragraph("fruit-forever", s["cell"]),
                Paragraph(str(last["t"]), s["cell"]),
                Paragraph(f"{int(last['n']):,}", s["cell"]),
                Paragraph(f"{float(last['mean_L']):.3f}", s["cell"]),
                Paragraph(f"{float(last['F']):.3f}", s["cell"]),
                Paragraph(f"{float(last['p_reach']):.3f}", s["cell"]),
                Paragraph("yes" if ff["extinct"] else "no", s["cell"]),
            ]
        )
    if len(rows) == 1:
        return None
    grid = Table(rows, colWidths=[0.55 * inch, 1.15 * inch, 0.55 * inch, 0.7 * inch, 0.8 * inch, 0.6 * inch, 0.75 * inch, 0.7 * inch])
    grid.setStyle(
        TableStyle(
            [
                ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("BACKGROUND", (0, 0), (-1, 0), colors.Color(0.92, 0.92, 0.92)),
            ]
        )
    )
    return grid


def build() -> Path:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    s = _styles()
    story = [
        Paragraph(TITLE, s["title"]),
        Paragraph("Working paper. Martial Systems LLC. Not investment advice. Not a live product.", s["meta"]),
        Paragraph(f"Generated {DATE}. Public tree: github.com/martialsystems/vial_nectar", s["meta"]),
        Paragraph("Revisions", s["h"]),
        Paragraph(
            f"{DATE}: First note. Locked question, Schwarz 2017 PER conjunction "
            "(MN9+MN2+MN6+MN8), fly_vial k=3 pairing, n=10,000, F bar 0.25, circuit=stub.",
            s["body"],
        ),
        Paragraph(
            "2026-09-20: FlyWire and MaleCNS sources added. PER citations unchanged.",
            s["body"],
        ),
        Paragraph("Question", s["h"]),
        Paragraph(QUESTION, s["body"]),
        Paragraph("PER readout (2026-09-18)", s["h"]),
        Paragraph(
            "The frozen feeding decision is a sugar gustatory-receptor input onto the "
            "proboscis extension reflex (PER) motor set. Schwarz et al. (2017) assign "
            "the four extension steps: MN9 lifts the rostrum, MN2 extends the haustellum, "
            "MN6 extends the labella, MN8 spreads the labella. Gordon and Scott (2009) "
            "identified MN9 (E49) as necessary and sufficient for rostrum lifting, a "
            "subprogram of PER, not the full reach. In this engine, extend is true only "
            "when MN9, MN2, MN6, and MN8 are all above theta. MN9 alone is scored as "
            "failure. MN1 retracts and is not required for reach success. Attractant is "
            "the nectary compound after fruit-off. Fruit sugar does not drive Gr5a in this kitchen.",
            s["body"],
        ),
        Paragraph(
            "Default overnight path is circuit=stub, labeled stub in JSON and in the finding line. "
            "It is a closed-form map of that frozen conjunction. It is not a connectome extract. "
            "Weights do not evolve. The evolving trait is proboscis_length.",
            s["body"],
        ),
        Paragraph("Kitchen", s["h"]),
        Paragraph(
            "Closed arena, n=10,000, sexes split, k=3 assortative pairing as fly_vial, "
            "no kinship cap. Fruit off at t_starve=5. Long-neck plants only, tube_depth=1.00, "
            "founder labellum L0=0.20. Failed reach: attempt cost, zero nectar. Length "
            "maintenance is always on. Census may fall. Parent measurement: fly_vial e2e22b7.",
            s["body"],
        ),
    ]
    story.extend(_finding_block(s))
    grid = _origin_table(s)
    if grid is not None:
        story.append(Paragraph("Origin table", s["h"]))
        story.append(grid)
        story.append(Spacer(1, 8))
    story.extend(
        [
            Paragraph("Accountability (2026-09-20)", s["h"]),
            Paragraph(
                "Results. Locked metrics are Python engine output at science lock "
                "afb7704. They were not generated by a language model.",
                s["body"],
            ),
            Paragraph(
                "Text. This note was drafted with Grok (xAI). The depositor reviewed "
                "the text against the locked logs and takes responsibility for it. "
                "No AI tool is an author.",
                s["body"],
            ),
            Paragraph("Cite this note (2026-09-20)", s["h"]),
            Paragraph(
                "This PDF is a note, not a finding and not a software deposit. "
                "Cite the lock on the tree: "
                "https://github.com/martialsystems/vial_nectar/tree/afb7704 "
                "SWHID: swh:1:snp:02586f7ce7a7c59872237657dd3c1831da135930 "
                "There is no DOI. The gist Artifact DOI cell stays empty until a 10. identifier exists.",
                s["body"],
            ),
            Paragraph("References", s["h"]),
            Paragraph(BERG_2026_APA, s["ref"]),
            Paragraph(DORKENWALD_2024_APA, s["ref"]),
            Paragraph(GORDON_SCOTT_2009_APA, s["ref"]),
            Paragraph(SCHWARZ_2017_APA, s["ref"]),
        ]
    )
    doc = SimpleDocTemplate(
        str(OUT),
        pagesize=letter,
        leftMargin=0.85 * inch,
        rightMargin=0.85 * inch,
        topMargin=0.75 * inch,
        bottomMargin=0.7 * inch,
        title=TITLE,
        author="Martial Systems LLC",
    )
    doc.build(story, onFirstPage=_page, onLaterPages=_page)
    return OUT


if __name__ == "__main__":
    path = build()
    print(path)
