# ConformalPrimaryWavefunction

*Topic: CelestialHolography. Source: `GppVerify/CelestialHolography/ConformalPrimaryWavefunction.lean` at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Namespace: `GppConformalPrimaryWavefunction`.*

The provenance of this module is GPP formalization of known result; external imported/cited (Mathlib gamma integral, extended by analytic continuation).

## Purpose

The subject of this module is massless conformal primary wavefunctions in ℝ^(1,d+1): null boundary vectors, the complex gamma integral, the regularised Mellin transform of the plane wave in closed form Γ(Δ)(ε − σ i q·X)^(−Δ), and the wave equation for the resulting primary.

## Main results (exact names)

- `minkowski_null_vector`
- `integral_cpow_mul_cexp_neg_mul_Ioi`
- `mellin_planeWave_eq`
- `box_conformalPrimary`
- `box_conformalPrimary_nullVec`

## Scope and hypotheses

The hypotheses are ε > 0 and Re Δ > 0 for the Mellin evaluation, and q null for the wave equation. The module contains no amplitudes and no OPE operator statements. The search terms for this module are conformal primary wavefunction, Mellin, plane wave, gamma integral.

## Citations
- S. Pasterski and S.-H. Shao (2017), *Conformal basis for flat space amplitudes*. Phys. Rev. D 96 (2017) 065022; arXiv:1705.01027.
- S. Pasterski, S.-H. Shao and A. Strominger (2017), *Flat space amplitudes and conformal symmetry of the celestial sphere*. Phys. Rev. D 96 (2017) 065026; arXiv:1701.00049.
- The Mathlib community (unknown), *Mathlib (Lean 4 mathematics library)*. It is an external imported and cited library, and version references in module headers vary (4.19.0-4.33.1).
