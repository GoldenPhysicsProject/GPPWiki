# CelestialGaussianFalsifier

*Topic: StringTheory. Source: `GppVerify/StringTheory/CelestialGaussianFalsifier.lean` at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Namespace: `GppCelestialGaussian`.*

The provenance of this module is falsifier/no-go.

## Purpose

The subject of this module is Gaussian factor G = exp(Σ(Δᵢ−1)²): entire, shadow-invariant, principal-series bounded and decaying, not identically 1; hence meromorphy, shadow covariance, and boundedness do not uniquely determine a coefficient, while prescribed soft residues exclude G.

## Main results (exact names)

- `G_differentiable`
- `G_principal`
- `norm_G_principal_le_one`
- `G_principal_tendsto_zero`
- `coefficientHypotheses_mul_G`
- `not_unique_under_basic_hypotheses`
- `not_uniquenessUnder_basic`
- `soft_residue_excludes_gaussian`

## Scope and hypotheses

The module refutes uniqueness under the three stated hypotheses at trivial weights. It does not refute uniqueness with soft-residue or other extra input. The search terms for this module are Gaussian falsifier, coefficient uniqueness, shadow covariance.

## Citations
- Daniel Toupin (Golden Physics Project) (unknown (version cited, year not given in source)), *Why String Theory Works (v4/v5 as cited in module headers)*. It is a GPP manuscript cited in StringTheory module headers.
