# LatticeShadowPrimeDelay

*Module `GppVerify/RiemannHypothesis/LatticeShadowPrimeDelay.lean`, namespace `GppLatticeShadow`.*

**Provenance:** `gpp-formalization-known` — classical SL₂(ℤ) Eisenstein scattering, GPP delay-split computation and celestial reading (novelty + classical-source audit flags).

**Aliases / search terms:** Eisenstein coefficient, scattering delay, archimedean plus prime delay, ζ′/ζ


## Purpose

On the celestial principal axis `Δ = 1 + iτ`, the spherical Eisenstein (cusp scattering) coefficient of `SL₂(ℤ)\ℍ` is `φ(Δ) = Λ(2−Δ)/Λ(Δ)` (`GppEisenstein.eisensteinCoeff`), which is unitary there (`ArithmeticEisensteinUnitarity`). This file computes its time delay and splits it.

## Place in the whole

This module splits the lattice scattering delay into its archimedean and prime parts.

## Main results

- `GppLatticeShadow.completed_ne_zero_of_re_one` — `lemma completed_ne_zero_of_re_one {s : ℂ} (h : s.re = 1) : completedRiemannZeta s ≠ 0`
- `GppLatticeShadow.lattice_line_hasDerivAt` — `theorem lattice_line_hasDerivAt (τ : ℝ) (hτ : τ ≠ 0) : HasDerivAt (fun u : ℝ => eisensteinCoeff (1 + u * I)) (-(I * (lamLog (1 - τ * I) + lamLog (1 + τ * I))) * eisensteinCoeff (1 + τ * I)) τ`
- `GppLatticeShadow.lamLog_split` — `theorem lamLog_split {s : ℂ} (hs : s.re = 1) (hs1 : s ≠ 1) : lamLog s = GppArchimedeanScattering.gInf s + deriv riemannZeta s / riemannZeta s`
- `GppLatticeShadow.lattice_delay_split` — `theorem lattice_delay_split (τ : ℝ) (hτ : τ ≠ 0) : lamLog (1 - τ * I) + lamLog (1 + τ * I) = (GppArchimedeanScattering.gInf (1 - τ * I) + GppArchimedeanScattering.gInf (1 + τ * I)) + (deriv riemannZeta (1 - τ * I) / riemannZeta (1 - τ * I) `
- `GppLatticeShadow.zeta_logDeriv_abel` — `theorem zeta_logDeriv_abel {s : ℂ} (hs : s.re = 1) (hs1 : s ≠ 1) : Tendsto (fun σ : ℝ => -LSeries (fun n => (ArithmeticFunction.vonMangoldt n : ℂ)) (s + σ)) (𝓝[>] 0) (𝓝 (deriv riemannZeta s / riemannZeta s))`
- `GppLatticeShadow.prime_delay_abel` — `theorem prime_delay_abel (τ : ℝ) (hτ : τ ≠ 0) : Tendsto (fun σ : ℝ => -LSeries (fun n => (ArithmeticFunction.vonMangoldt n : ℂ)) (1 - τ * I + σ) + -LSeries (fun n => (ArithmeticFunction.vonMangoldt n : ℂ)) (1 + τ * I + σ)) (𝓝[>] 0) (𝓝 (deri`


## Citations

- Daniel Toupin (2026), *s = Δ: The Riemann CFT*. Its relation to this article is celestial/lattice framing. Unpublished GPP preprint (v12 at 2026-12-16 record); arXiv/DOI unknown — audit flag.

## Reading path

[s = Δ](../concepts/s-equals-delta.md) · [e_corr sewing identity](../concepts/e-corr-sewing-identity.md) · [COVERAGE](../COVERAGE.md)

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
