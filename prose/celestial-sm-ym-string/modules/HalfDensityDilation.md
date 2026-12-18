# HalfDensityDilation

*Topic: CelestialHolography. Source: `GppVerify/CelestialHolography/HalfDensityDilation.lean` at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Namespace: `GppHalfDensityDilation`.*

The provenance of this module is GPP formalization of known result.

## Purpose

The subject of this module is half-density dilations (U_a f)(x) = a^(d/2) f(ax) in every boundary dimension: L²-norm preservation, homogeneous modes as eigenvectors, and unit modulus exactly on Re Δ = d/2, equivalently the shadow-equals-conjugation condition.

## Main results (exact names)

- `integral_normSq_dilate`
- `dilate_homogeneous`
- `norm_eigen`
- `norm_eigen_eq_one_iff`
- `norm_eigen_eq_one_iff_shadow`

## Scope and hypotheses

The setting is a finite-dimensional real inner-product space with additive Haar measure. The scale satisfies a > 0, and the if-and-only-if statement requires a ≠ 1. The search terms for this module are half-density, dilation unitarity, principal series.

## Citations
- S. Pasterski and S.-H. Shao (2017), *Conformal basis for flat space amplitudes*. Phys. Rev. D 96 (2017) 065022; arXiv:1705.01027.
