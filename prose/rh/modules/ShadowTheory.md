# ShadowTheory

*Module `GppVerify/RiemannHypothesis/ShadowTheory.lean`, namespace `GppShadowTheory`.*

**Provenance:** `definition-construction` (GPP axiom package) + `gpp-native-novel` (forcing/equivalence theorems) + `conjecture-open` (identification proposition).

**Aliases / search terms:** shadow theory axioms, shadowZeta, arithmetic reflection positivity, ModelIdentification


## Purpose

This module is the Lean shape of `MuseResearch/shadow-theory-axiom-package-2026-11-15.md` (GPP-bridge; Turbo's build order, bridge `9f0e414`; Flint-audited with three edits). Daniel's direction was to do for the `d = 1` shadow theory what Segal, VOA, and the bootstrap did for CFT, which is to distil the axioms from the built object.

## Place in the whole

This module contains the axiom package of the d = 1 shadow theory and the arithmetic model `shadowZeta`, and the identification proposition lives here.

## Main results

- `GppShadowTheory.spectralTransform_conj` — `theorem spectralTransform_conj (g : ℝ → ℝ) (s : ℂ) : spectralTransform g (starRingEnd ℂ s) = starRingEnd ℂ (spectralTransform g s)`
- `GppShadowTheory.gram_im_eq_zero` — `theorem gram_im_eq_zero (f : T.Test) : (T.gram f).im = 0`
- `GppShadowTheory.principalSeries_of_shadowTheory` — `theorem principalSeries_of_shadowTheory (hA3 : T.ReflectionPositive) : ∀ ρ ∈ T.W, ρ.re = 1 / 2`
- `GppShadowTheory.shadowZeta_W` — `theorem shadowZeta_W : shadowZeta.W = nontrivialZeros`
- `GppShadowTheory.shadowZeta_reflectionPositive_iff_arp` — `theorem shadowZeta_reflectionPositive_iff_arp : shadowZeta.ReflectionPositive ↔ ArithmeticReflectionPositivity`
- `GppShadowTheory.rh_of_shadowModel` — `theorem rh_of_shadowModel (harp : ArithmeticReflectionPositivity) : ∀ ρ ∈ nontrivialZeros, ρ.re = 1 / 2`
- `GppShadowTheory.reflectionPositive_transport` — `theorem reflectionPositive_transport {T C : ShadowTheory} (φ : ShadowIso T C) (hC : C.ReflectionPositive) : T.ReflectionPositive`
- `GppShadowTheory.rh_of_identification` — `theorem rh_of_identification (C : ShadowTheory) (hC : C.ReflectionPositive) (φ : ShadowIso shadowZeta C) : ∀ ρ ∈ nontrivialZeros, ρ.re = 1 / 2`
- `GppShadowTheory.arp_of_identification` — `theorem arp_of_identification (C : ShadowTheory) (hC : C.ReflectionPositive) (φ : ShadowIso shadowZeta C) : ArithmeticReflectionPositivity`
- `GppShadowTheory.modelIdentification_iff_arp` — `theorem modelIdentification_iff_arp : ModelIdentification ↔ ArithmeticReflectionPositivity`


## Citations

- Golden Physics Project (2026), *MuseResearch/shadow-theory-axiom-package-2026-11-15.md (GPP-bridge)*. Its relation to this article is source package. Turbo build order, Daniel's direction, Flint-audited per module record.
- Daniel Toupin (2026), *s = Δ: The Riemann CFT*. Its relation to this article is programme context. Unpublished GPP preprint (v12 at 2026-12-16 record); arXiv/DOI unknown — audit flag.
- Sabrina Pasterski, Shu-Heng Shao (2017), *A Conformal Basis for Flat Space Amplitudes* — arXiv:1705.01027 — doi:10.1103/PhysRevD.96.065022 — https://arxiv.org/abs/1705.01027. Its relation to this article is celestial shadow context. Cited in GPPVerify blueprint (principal series Δ=d/2+iν, §4.2, eqs. (4.7)–(4.9)).

## Reading path

[s = Δ](../concepts/s-equals-delta.md) · [e_corr sewing identity](../concepts/e-corr-sewing-identity.md) · [COVERAGE](../COVERAGE.md)

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
