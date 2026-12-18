# Shadow involution and fixed line

**Provenance:** `gpp-formalization-known` (classical shadow involution, GPP formalization) with GPP-native reading at d = 1 (s ↦ 1−s).

**Aliases / search terms:** shadow transform, Δ ↦ d−Δ, fixed locus, principal line, reciprocity equals adjoint


## What it says
The shadow involution pairs a conformal dimension Δ with d − Δ. Applied twice it returns Δ. Its fixed locus, where Δ equals its own shadow in real part, is the line Re(Δ) = d/2. At d = 1 this is s ↦ 1 − s with fixed line Re(s) = 1/2; at d = 2 it is Δ ↦ 2 − Δ with fixed line Re(Δ) = 1, the celestial principal axis. Neither half of the pair is negative or secondary: the two sides are each other's explicit opposites, and sign lives in the reading, not in either half.

On the fixed line, shadow and complex conjugation agree: for Re(s) = 1/2, conj(s) = 1 − s. That agreement is the algebraic core of unitarity in this picture — reciprocity (the functional equation) coincides with the Hilbert adjoint exactly on the line.

## Exact status in Lean
The involution is proved at several levels. In the 1D celestial theory, the proved statements are `GppConformalShadow.shadow_shadow` (J² = 1 for the shadow inversion (Jf)(x) = x⁻¹f(x⁻¹)), `shadow_dil` (J D_a J = D_{1/a}), `shadow_cpow` (J exchanges weight ρ with 1 − ρ), and `mellin_shadow` (the Mellin transform of Jf at s is that of f at 1 − s). The Cayley form is `GppCayleyShadowAdjointBridge.beta_shadow_eq_adjoint_iff_critical`: shadow equals adjoint in the β coordinate exactly when Re(s) = 1/2. The zero-side involution ρ ↦ 1 − conj(ρ) has fixed locus exactly the critical line (`GppWeilCriterion.zetaInvolution_fixed_iff`).

## Key Lean names
- `GppConformalShadow.shadow`, `.shadow_shadow`, `.shadow_cpow`, `.mellin_shadow`
- `GppCayleyShadowAdjointBridge.beta_shadow_eq_inv`, `.beta_shadow_eq_adjoint_iff_critical`, `.conj_eq_shadow_of_critical`
- `GppWeilCriterion.zetaInvolution`, `.zetaInvolution_fixed_iff`


## Citations

- Sabrina Pasterski, Shu-Heng Shao (2017), *A Conformal Basis for Flat Space Amplitudes* — arXiv:1705.01027 — doi:10.1103/PhysRevD.96.065022 — https://arxiv.org/abs/1705.01027. Its relation to this article is celestial shadow/principal-series context. Cited in GPPVerify blueprint (principal series Δ=d/2+iν, §4.2, eqs. (4.7)–(4.9)).
- Daniel Toupin (2026), *s = Δ: The Riemann CFT*. Its relation to this article is d = 1 reading in the s = Δ programme. Unpublished GPP preprint (v12 at 2026-12-16 record); arXiv/DOI unknown — audit flag.

## Reading path
[s = Δ](s-equals-delta.md) → [Disk coordinate, anti-origin, hemispheres](disk-coordinate-anti-origin.md) → modules `ConformalShadow`, `CayleyShadowAdjointBridge`.


---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
