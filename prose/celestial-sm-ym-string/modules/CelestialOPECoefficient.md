# CelestialOPECoefficient

*Topic: StringTheory. Source: `GppVerify/StringTheory/CelestialOPECoefficient.lean` at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Namespace: `GppCelestialOPE`.*

The provenance of this module is GPP formalization of known result (beta coefficient); falsifier component for Gaussian factor.

## Purpose

The subject of this module is the celestial OPE coefficient B(Δ₁−1, Δ₂−1): symmetry, shift recurrences under nonvanishing hypotheses, soft residue 1 at Δ₁ → 1, beta and simplex integral form for Re Δᵢ > 1, and exclusion of the two-variable Gaussian factor by residue matching.

## Main results (exact names)

- `opeCoeff_comm`
- `opeCoeff_softResidue₁`
- `opeCoeff_softResidue₂`
- `soft_residue_matching_excludes_gauss₂`
- `opeCoeff_eq_betaIntegral`
- `opeCoeff_eq_simplex`

## Scope and hypotheses

The residue hypotheses require that Δ₂−1, respectively Δ₁−1, is not a nonpositive integer. The module contains coefficient analysis only, and no operator OPE is constructed. The search terms for this module are celestial OPE, beta function, soft residue.

## Citations
- Daniel Toupin (Golden Physics Project) (unknown (version cited, year not given in source)), *Why String Theory Works (v4/v5 as cited in module headers)*. It is a GPP manuscript cited in StringTheory module headers.
- The Mathlib community (unknown), *Mathlib (Lean 4 mathematics library)*. It is an external imported and cited library, and version references in module headers vary (4.19.0-4.33.1).
