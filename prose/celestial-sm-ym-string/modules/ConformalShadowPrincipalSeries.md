# ConformalShadowPrincipalSeries

*Topic: CelestialHolography. Source: `GppVerify/CelestialHolography/ConformalShadowPrincipalSeries.lean` at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Namespace: `GppConformalShadowPrincipalSeries`.*

The provenance of this module is GPP formalization of known result; dictionary statements GPP-native framing (conservative).

## Purpose

The subject of this module is the general-dimension shadow algebra: the involution Δ ↦ d − Δ, its agreement with conjugation exactly on Re Δ = d/2, the d = 1 arithmetic specialization s ↦ 1 − s, the doubled d = 2 celestial form under Δ = 2s, and the anti-linear reflection fixing the principal axis pointwise.

## Main results (exact names)

- `conformalShadow_involutive`
- `conformalShadow_eq_conj_iff`
- `one_dimensional_shadow_eq_arithmetic`
- `one_dimensional_shadow_eq_conj_iff`
- `doubled_arithmetic_shadow_eq_two_dimensional`
- `critical_line_iff_two_dimensional_principal`
- `antiLinearShadow_fixed_iff`
- `arithmetic_antiLinearShadow_fixed_iff`
- `celestial_antiLinearShadow_fixed_iff`
- `arithmetic_fixed_iff_celestial_fixed`

## Scope and hypotheses

The module contains representation-theoretic identities about labels only. The header states that no zeta-zero statement is used. The search terms for this module are shadow involution, principal series, critical line, anti-linear reflection.

## Citations
- S. Pasterski and S.-H. Shao (2017), *Conformal basis for flat space amplitudes*. Phys. Rev. D 96 (2017) 065022; arXiv:1705.01027.
- S. Pasterski, S.-H. Shao and A. Strominger (2017), *Flat space amplitudes and conformal symmetry of the celestial sphere*. Phys. Rev. D 96 (2017) 065026; arXiv:1701.00049.
- A. W. Knapp and E. M. Stein (1971), *Intertwining operators for semisimple groups*. Ann. of Math. (2) 93 (1971), 489-578.
