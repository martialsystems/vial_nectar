# Agent notes: vial_nectar

MITNC-1.0. Closed-form NumPy generation engine. Not a fork of vial_sanguis, vial_sanguis2, vial_morsus, vial_culex, or vial_handoff.

Question: In a closed arena of N=10,000 diploid flies, sexes split, pairing as fly_vial (k=3 assortative unless I say random), with fruit off and the only caloric reward a compound that exists only at the bottom of fixed long-neck nectaries, does mean proboscis length reach ≥ tube_depth and stay there with F ≤ 0.25 on ≥2/3 seeds?

Sibling of fly_vial. Not an arm on the sanguis tree.

## Five laws

1. Closed arena. No fly immigration.
2. Load required. Hidden recessives exist. Load is excluded from mating similarity.
3. Census may fall. Never invent adults.
4. Nectar only if PER succeeds and L ≥ tube_depth. Failed reach is zero nectar. No short flowers.
5. Frozen sugar-GRN to PER motors. Schwarz 2017: success is MN9+MN2+MN6+MN8, not MN9 alone. Stub labeled stub. Length is the evolving trait. No connectome stepper. No pierce kitchen.

Energy patch: fly_vial fitness is courtship, not calories. The diet-family host-era curve (survive_steep_host=250) wipes the vial before length can be scored. This git uses caloric nectar energy and a milder post-fruit survival so a bottleneck can exist. Length maintenance is always on. Do not copy survive_steep_host=250.

Do not pin GraphForge. Do not reuse vialforge. VBD is the finish gate.
Do not invent a mating system. k=3 as fly_vial. No kinship cap.
Do not evolve MaleCNS / FlyWire weights. Do not restamp fly_climax or the P1/mAL slice.
Do not reopen pierce / saliva / mosquito theft.
Do not soften the nectary attractant into general fruit sugar.
Do not call the stub the connectome.
1 of 3 is a fail. Do not average.
If length only clears at F>0.25, that is Other, not a cap patch.

Claim ban: do not write that this is an origin of hawkmoths, hummingbirds, or long-tongued bees.
Allowed claim: mean proboscis length can or cannot reach tube_depth and stay there with F ≤ 0.25 under this kitchen.

Frozen origin: n=10000, n_ceiling=12000, t_starve=5, generations=2500,
seeds 1 2 3, k=3, kinship cap off, z_max=3.0, tube_depth=1.0, L0=0.20,
circuit=stub, PER motors MN9 MN2 MN6 MN8.

PASS (>=2 of 3 knn seeds): mean L ≥ tube_depth for 10 consecutive gens with F ≤ 0.25
throughout that window; live census; fruit-forever mean L stays below tube_depth at t=400.
Extinct cannot PASS.

Origin locked: 0 of 3 k-NN seeds. Extinct after fruit-off. Length never cleared.
LONG_ARM.md state is halt. Next legal node is none.

Autonomous continue is allowed only along LONG_ARM.md.
Curiosity is not a transition.
Unfreezing a diet knob is a halt.

This repo only (not the home VBD pack).

## Verify

`python3 ~/agent_laws_verify_before_done/vbd_gate.py check --app-root . --claim-done`
`.venv/bin/python -m pytest`
