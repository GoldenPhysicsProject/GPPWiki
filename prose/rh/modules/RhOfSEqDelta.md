# RhOfSEqDelta

*Module `GppVerify/RiemannHypothesis/RhOfSEqDelta.lean`, namespace `GppShadowTheory`.*

**Provenance:** `gpp-native-novel` + `conjecture-open` hypothesis (`ShadowIso shadowZeta C` is assumed, not constructed).

**Aliases / search terms:** closing composition, identification implies RH


## Purpose

The arithmetic model `shadowZeta` is the shadow theory whose weights are the nontrivial zeros of `ζ`. A shadow theory `C` with reflection positivity whose character transform and pairing agree with the arithmetic model's — an isomorphism of shadow theories `ShadowIso shadowZeta C` — is the identification of the arithmetic spectral datum with a theory whose dimensions are the conformal dimensions `Δ`. The module treats such a `C`.

## Place in the whole

This module gives the closing composition of the s = Δ package, in which the identification together with reflection positivity gives Mathlib's `RiemannHypothesis`.

## Main results

- `GppShadowTheory.riemannHypothesis_of_s_eq_delta` — `theorem riemannHypothesis_of_s_eq_delta (C : ShadowTheory) (hC : C.ReflectionPositive) (φ : ShadowIso shadowZeta C) : RiemannHypothesis`


## Citations

- Daniel Toupin (2026), *s = Δ: The Riemann CFT*. Its relation to this article is programme paper. Unpublished GPP preprint (v12 at 2026-12-16 record); arXiv/DOI unknown — audit flag.
- Levent Alpöge (2026), *title unknown — audit flag*. Its relation to this article is external RH proof context only. External proof of the RH statement, November 2026 per GPP record; title/arXiv/DOI unknown — audit flag.

## Reading path

[s = Δ](../concepts/s-equals-delta.md) · [e_corr sewing identity](../concepts/e-corr-sewing-identity.md) · [COVERAGE](../COVERAGE.md)

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
