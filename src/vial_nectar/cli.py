# Copyright (c) 2026 Martial Systems LLC
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from vial_nectar.config import RunConfig
from vial_nectar.population import run_generations, write_run

BANNER = "Closed vial. Costly long proboscis vs fixed long-neck nectaries."
REPO = Path(__file__).resolve().parents[2]


def _parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="vial-nectar", description=BANNER)
    sub = p.add_subparsers(dest="cmd", required=True)
    run = sub.add_parser("run")
    run.add_argument("--arm", default="knn", choices=["knn", "random"])
    run.add_argument("--mode", default="knn", choices=["knn", "random"])
    run.add_argument("--k", type=int, default=3)
    run.add_argument("--generations", type=int, default=2500)
    run.add_argument("--n", type=int, default=10000)
    run.add_argument("--seed", type=int, default=1)
    run.add_argument("--starve-at", type=int, default=5)
    run.add_argument("--tube-depth", type=float, default=1.0)
    run.add_argument("--circuit", default="stub", choices=["stub", "hero"])
    run.add_argument("--hero-n", type=int, default=0)
    run.add_argument("--out", type=Path, default=REPO / "logs" / "run.json")
    run.add_argument("--fruit-forever", action="store_true")
    run.add_argument("--n-floor", type=int, default=8)
    return p


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    if args.cmd != "run":
        return 2
    mate = "random" if args.arm == "random" or args.mode == "random" else "assortative_knn"
    cfg = RunConfig(
        n=args.n,
        generations=args.generations,
        seed=args.seed,
        t_starve=args.starve_at,
        fruit_forever=bool(args.fruit_forever),
        mating_mode=mate,
        k=args.k,
        arm=args.arm,
        tube_depth=float(args.tube_depth),
        circuit=str(args.circuit),
        hero_n=int(args.hero_n),
        n_floor=args.n_floor,
        fail_n_min=args.n_floor,
    )
    out = Path(args.out)
    result = run_generations(cfg, jsonl_path=out.with_suffix(".jsonl"))
    write_run(result, out)
    last = result["generations"][-1]
    ev = result["pass_eval"]
    print(
        json.dumps(
            {
                "t": last["t"],
                "n": last["n"],
                "F": last["F"],
                "mean_L": last["mean_L"],
                "max_L": last["max_L"],
                "tube_depth": last["tube_depth"],
                "p_reach": last["p_reach"],
                "share_nectar": last["share_nectar"],
                "circuit": result["circuit"],
                "min_n": result.get("min_n"),
                "t_held_length": result.get("t_held_length"),
                "extinct": result["extinct"],
                "pass": ev["pass"],
                "reasons": ev["reasons"],
            }
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
