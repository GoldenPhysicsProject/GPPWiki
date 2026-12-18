# QuaternionicHopfClutching

*Topic: YangMills. Source: `GppVerify/YangMills/QuaternionicHopfClutching.lean` at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Namespace: `GppQuaternionicHopf`.*

The provenance of this module is GPP formalization of finite identities from a cited discovery construction (conservative).

## Purpose

The subject of this module is the quaternionic Hopf clutching finite identities: Q(q)ᴴQ(q) = |q|²·1, det Q(q) = |q|², normalized clutching map lands in SU(2) for q ≠ 0, U(2) locus is the unit sphere, and radial integral ∫₀^∞ r³/(1+r²)⁴ dr = 1/12.

## Main results (exact names)

- `qmat_conjTranspose_mul_self`
- `det_qmat`
- `clutch_mem_SU2`
- `qmat_mem_unitary_iff`
- `radial_integral`

## Scope and hypotheses

The module contains finite identities and one radial integral. Instanton charge assembly from these factors is header arithmetic and is not a separate theorem. The search terms for this module are Hopf fibration, clutching, SU(2) instanton, quaternion.

## Citations

No citation is recorded in the source for this entry, and the citation is therefore unknown.
