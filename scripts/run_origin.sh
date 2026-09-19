#!/bin/sh
# Copyright (c) 2026 Martial Systems LLC
# Origin overnight: 3 knn, 3 random, fruit-forever. circuit=stub.
set -e
ROOT="$(CDPATH= cd -- "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
PY="${ROOT}/.venv/bin/python"
mkdir -p logs
"$PY" -m vial_nectar run --arm knn --seed 1 --n 10000 --generations 2500 \
  --starve-at 5 --tube-depth 1.0 --circuit stub --out logs/knn_2500_s1.json
"$PY" -m vial_nectar run --arm knn --seed 2 --n 10000 --generations 2500 \
  --starve-at 5 --tube-depth 1.0 --circuit stub --out logs/knn_2500_s2.json
"$PY" -m vial_nectar run --arm knn --seed 3 --n 10000 --generations 2500 \
  --starve-at 5 --tube-depth 1.0 --circuit stub --out logs/knn_2500_s3.json
"$PY" -m vial_nectar run --arm random --seed 1 --n 10000 --generations 2500 \
  --starve-at 5 --tube-depth 1.0 --circuit stub --out logs/random_2500_s1.json
"$PY" -m vial_nectar run --arm random --seed 2 --n 10000 --generations 2500 \
  --starve-at 5 --tube-depth 1.0 --circuit stub --out logs/random_2500_s2.json
"$PY" -m vial_nectar run --arm random --seed 3 --n 10000 --generations 2500 \
  --starve-at 5 --tube-depth 1.0 --circuit stub --out logs/random_2500_s3.json
"$PY" -m vial_nectar run --arm knn --seed 1 --n 10000 --generations 400 \
  --starve-at 5 --tube-depth 1.0 --circuit stub --fruit-forever \
  --out logs/fruit_forever_400_s1.json
echo ORIGIN_DONE
