# KoideRelation

*Topic: StandardModel. Source: `GppVerify/StandardModel/KoideRelation.lean` at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Namespace: `GppKoide`.*

The provenance of this module is GPP formalization of known trigonometric identity; empirical ratio taken as given.

## Purpose

The subject of this module is the Koide phase-sum layer: Σ cos(2πg/3 − δ) = 0 as a universally quantified real identity, and the algebra that Q = 2/3 in Q = (1+ε²/2)/3 forces ε² = 2 and ε = √2 for ε ≥ 0.

## Main results (exact names)

- `koide_phase_sum_zero`
- `koide_epsilon_sq_two`
- `koide_epsilon_eq_sqrt_two`

## Scope and hypotheses

The quadratic phase sum and the Q formula are taken as given from the source. The empirical value Q = 2/3 is input, and no lepton masses are derived. The search terms for this module are Koide relation, phase sum, generations.

## Citations
- Daniel Toupin (Golden Physics Project) (unknown (version cited, year not given in source)), *On the Nature of Nature (v5.2 / v5.2.1.3 as cited in module headers)*. It is a GPP manuscript cited in ThreeGenerations.lean and KoideRelation.lean.
