#!/usr/bin/env python3
# Copyright (c) 2026 Martial Systems LLC
"""Origin plots: length vs tube_depth, F vs 0.25, n, nectar share."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOGS = ROOT / "logs"
OUT = ROOT / "figures"


def _load(name: str) -> dict | None:
    path = LOGS / name
    if not path.is_file():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> int:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    OUT.mkdir(parents=True, exist_ok=True)
    runs = []
    for seed in (1, 2, 3):
        knn = _load(f"knn_2500_s{seed}.json")
        if knn is not None:
            runs.append(("knn", seed, knn))
        rnd = _load(f"random_2500_s{seed}.json")
        if rnd is not None:
            runs.append(("random", seed, rnd))
    ff = _load("fruit_forever_400_s1.json")
    if not runs and ff is None:
        print("no origin JSON")
        return 1

    fig, axes = plt.subplots(2, 2, figsize=(8.5, 6.5))
    ax_l, ax_f, ax_n, ax_e = axes.ravel()
    for mate, seed, run in runs:
        gens = run["generations"]
        t = [g["t"] for g in gens]
        ls = "-" if mate == "knn" else "--"
        ax_l.plot(t, [g["mean_L"] for g in gens], ls, lw=1, label=f"{mate} s{seed}")
        ax_f.plot(t, [g["F"] for g in gens], ls, lw=1)
        ax_n.plot(t, [g["n"] for g in gens], ls, lw=1)
        ax_e.plot(t, [g["share_nectar"] for g in gens], ls, lw=1)
    depth = 1.0
    if runs:
        depth = float(runs[0][2]["config"]["tube_depth"])
    ax_l.axhline(depth, color="k", lw=0.8)
    ax_f.axhline(0.25, color="k", lw=0.8)
    ax_l.set_ylabel("mean L")
    ax_f.set_ylabel("F")
    ax_n.set_ylabel("n")
    ax_e.set_ylabel("nectar share")
    ax_e.set_xlabel("t")
    ax_n.set_xlabel("t")
    ax_l.legend(fontsize=7, loc="best")
    fig.tight_layout()
    fig.savefig(OUT / "origin.png", dpi=140)
    plt.close(fig)
    print(OUT / "origin.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
