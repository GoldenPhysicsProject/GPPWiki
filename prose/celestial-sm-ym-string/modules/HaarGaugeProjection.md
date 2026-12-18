# HaarGaugeProjection

*Topic: YangMills. Source: `GppVerify/YangMills/HaarGaugeProjection.lean` at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Namespace: `GppHaarGaugeProjection`.*

The provenance of this module is GPP formalization of known result; external imported/cited (Mathlib Haar uniqueness).

## Purpose

The subject of this module is Haar averaging as projection onto invariant functions for compact groups, exact unnormalized-mass correction P² = (mass)•P, and the finite gauge-group averaging projection with range exactly the invariant functions.

## Main results (exact names)

- `haarAvg_idempotent`
- `haarAvg_of_invariant`
- `haarAvg_range_iff_const`
- `invariant_iff_const`
- `haarAvg_haarAvg`
- `haarAvg_idempotent_iff_mass_one`
- `haarAvg_self_adjoint`
- `gaugeAvg_invariant`
- `gaugeAvg_idempotent`
- `gaugeAvg_range_iff_invariant`

## Scope and hypotheses

Normalization μ univ = 1 is a stated hypothesis where idempotence is claimed. The finite layer assumes a finite gauge group action. The search terms for this module are Haar measure, gauge averaging, projection, gauge invariance.

## Citations
- The Mathlib community (unknown), *Mathlib (Lean 4 mathematics library)*. It is an external imported and cited library, and version references in module headers vary (4.19.0-4.33.1).
