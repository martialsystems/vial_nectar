# vial_nectar

In a closed arena of N=10,000 diploid flies, sexes split, pairing as fly_vial (k=3 assortative unless I say random), with fruit off and the only caloric reward a compound that exists only at the bottom of fixed long-neck nectaries, does mean proboscis length reach ≥ tube_depth and stay there with F ≤ 0.25 on ≥2/3 seeds?

No. 0 of 3 k-NN seeds. All three extinct after fruit-off (last live t=33 to 35). Mean L stayed near founder labellum 0.20. Max L never reached tube_depth=1.00. p_reach=0. circuit=stub. Random arms died the same way (last live t=36 to 37). Fruit-forever t=400: n=12,000, mean L=0.2205, max L=0.599, still below depth. Science lock `afb7704`.

Parent measurement: [fly_vial](https://github.com/martialsystems/fly_vial) `@e2e22b7`. Sibling kitchens: [vial_culex](https://github.com/martialsystems/vial_culex), [vial_handoff](https://github.com/martialsystems/vial_handoff). Not an arm on [vial_sanguis](https://github.com/martialsystems/vial_sanguis). PER motors: Schwarz et al. (2017), MN9+MN2+MN6+MN8. MN9 alone is not success (Gordon & Scott, 2009, is the rostrum-lift subprogram).

## Origin

n=10,000, t_starve=5, 2,500 generations scheduled, seeds 1 to 3. k=3 assortative, kinship cap off. Random mating control. Fruit-forever t=400. tube_depth=1.00. L0=0.20. z_max=3.0. circuit=stub.

Copied from `logs/knn_2500_s{1,2,3}.json`, `logs/random_2500_s{1,2,3}.json`, `logs/fruit_forever_400_s1.json`. Last-live rows:

| seed | mate | last live t | last n | last F | mean L | max L | p_reach | extinct |
|-----:|------|------------:|-------:|-------:|-------:|------:|--------:|:-------:|
| 1 | knn | 33 | 1 | 0.000 | 0.200 | 0.200 | 0 | yes |
| 2 | knn | 35 | 3 | 0.000 | 0.211 | 0.234 | 0 | yes |
| 3 | knn | 33 | 3 | 0.000 | 0.221 | 0.263 | 0 | yes |
| 1 | random | 36 | 9 | 0.000 | 0.210 | 0.247 | 0 | yes |
| 2 | random | 36 | 5 | 0.000 | 0.222 | 0.263 | 0 | yes |
| 3 | random | 37 | 1 | 0.000 | 0.200 | 0.200 | 0 | yes |
| 1 | fruit-forever | 400 | 12,000 | 0.208 | 0.220 | 0.599 | 0 | no |

None reached the tube. None were fallback-dominated (no kinship cap). PASS requires >=2 of 3 k-NN seeds. 0 of 3 is a fail. Do not average. Do not add a short source. Halt.

Findings PDF: `docs/vial-nectar-findings.pdf` (APA references: Schwarz et al., 2017; Gordon & Scott, 2009).

## Methods card

Copied from `METHODS.yaml`.

| Field | Value |
|-------|-------|
| Object | unconstrained evolutionary toy |
| Status | Halt |
| Falsifier | at least 2 of 3 k-NN seeds with mean L >= tube_depth=1.00 and F <= 0.25 |
| n / seeds | PASS requires at least 2 of 3 k-NN seeds; 0 of 3 is a fail |
| Science lock | `afb7704` |
| Pre-specified | false |


## How to run

```text
python3.12 -m venv .venv
.venv/bin/python -m pip install -e ".[dev]"
.venv/bin/python -m pytest
.venv/bin/python -m vial_nectar run --arm knn --seed 1 --generations 2500 \
  --n 10000 --starve-at 5 --tube-depth 1.0 --circuit stub \
  --out logs/knn_2500_s1.json
```

## Files

| Path | Role |
|------|------|
| `src/vial_nectar/` | config, genome, diet, plants, circuits, fitness, mating, inheritance, population, metrics, cli |
| `METHODS.yaml` | Methods card |
| `CITATION.cff` | Citation file; DOI empty until a deposit exists |
| `AGENTS.md` | Five laws. VBD gate. No GraphForge. Energy patch. |
| `LONG_ARM.md` | origin fail; next legal node: none |
| `tests/` | five laws, PER conjunction, length cost, fruit-forever, origin locks |
| `scripts/plot_origin.py` | length vs depth, F, n, feed success |
| `scripts/build_findings_pdf.py` | findings PDF, APA references |
| `docs/vial-nectar-findings.pdf` | working paper; rebuilt from origin JSON |
| `logs/knn_2500_s{1,2,3}.json` | origin k-NN locks |
| `logs/random_2500_s{1,2,3}.json` | origin random locks |
| `logs/fruit_forever_400_s1.json` | fruit-forever lock |

Do not pin GraphForge. Do not restamp fly_vial `e2e22b7`. Do not call the stub the connectome.

[Fly research index](https://gist.github.com/martialsystems/12835f747d6360781f3cc7f91f243178)
