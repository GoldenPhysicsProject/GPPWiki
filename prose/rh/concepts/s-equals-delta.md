# s = Δ

**Provenance:** `gpp-native-novel` (identification framing, Daniel Toupin) + `conjecture-open` (construction of the identification / three adjoined items) + `external-imported` context (Alpöge's RH proof, not GPP's).

**Aliases / search terms:** s = Δ, shadow dimension, critical line as fixed line, Riemann CFT, why zeros on the line


## What it says
In a conformal theory in boundary dimension d, an operator of dimension Δ has a shadow partner of dimension d − Δ. The shadow involution Δ ↦ d − Δ has fixed line Re(Δ) = d/2, the principal-series line, where representations are unitary. The identification **s = Δ** says that Riemann's variable s is this dimension at d = 1: the functional-equation symmetry s ↦ 1 − s is the shadow involution, and the critical line Re(s) = 1/2 is its fixed line. On this reading the zeros lie on the line for the same reason principal-series representations are unitary: a reflection-positive theory has its weights on the fixed line of its shadow involution.

The identity s = Δ itself is not conditional. What is incomplete is the current derivation/package: the d = 1 theory is being built whole, and three items in the sewing identification (unitary local characters with Tate functionals at finite places; global compatibility of those characters; the archimedean character trivial on ℝ>0) are presently adjoined rather than derived. Deriving those three items is the open work; see [e_corr](e-corr-sewing-identity.md).

## Exact status in Lean
The closing composition is proved. `GppShadowTheory.rh_of_identification` shows that a reflection-positive shadow theory C isomorphic to the arithmetic model (`ShadowIso shadowZeta C`) puts every nontrivial zero on Re = 1/2, and `GppShadowTheory.riemannHypothesis_of_s_eq_delta` (module `RhOfSEqDelta`) composes this with the strip-to-Mathlib step to give Mathlib's `RiemannHypothesis`. The isomorphism itself is the open proposition: it is a hypothesis of those theorems, named in their statements, and constructing it is the identification programme. The Riemann Hypothesis as a statement was proved by Levent Alpöge in November 2026; the GPP programme is the theory of *why* the zeros are on the line, with s = Δ as the explanation and unitarity forcing Re(Δ) = 1/2.

## Key Lean names
- `GppShadowTheory.ShadowTheory`, `GppShadowTheory.shadowZeta`, `GppShadowTheory.ShadowIso`
- `GppShadowTheory.principalSeries_of_shadowTheory` states that reflection positivity puts every weight on Re = 1/2.
- `GppShadowTheory.rh_of_identification`, `GppShadowTheory.riemannHypothesis_of_s_eq_delta`
- `GppShadowTheory.modelIdentification_iff_arp` states that the identification is equivalent to arithmetic reflection positivity.


## Citations

- Daniel Toupin (2026), *s = Δ: The Riemann CFT*. Its relation to this article is programme paper. Unpublished GPP preprint (v12 at 2026-12-16 record); arXiv/DOI unknown — audit flag.
- Levent Alpöge (2026), *title unknown — audit flag*. Its relation to this article is RH statement proved externally, Nov 2026; GPP is the theory of why. External proof of the RH statement, November 2026 per GPP record; title/arXiv/DOI unknown — audit flag.
- Sabrina Pasterski, Shu-Heng Shao (2017), *A Conformal Basis for Flat Space Amplitudes* — arXiv:1705.01027 — doi:10.1103/PhysRevD.96.065022 — https://arxiv.org/abs/1705.01027. Its relation to this article is celestial principal-series/shadow context. Cited in GPPVerify blueprint (principal series Δ=d/2+iν, §4.2, eqs. (4.7)–(4.9)).
- John Tate (1950), *Fourier Analysis in Number Fields and Hecke's Zeta Functions*. Its relation to this article is Tate functionals at finite places: adjoined level 1.

## Reading path
[Shadow involution and fixed line](shadow-involution-fixed-line.md) → [Principal series](principal-series.md) → [e_corr sewing identity](e-corr-sewing-identity.md) → module articles `ShadowTheory`, `RhOfSEqDelta`.


---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
