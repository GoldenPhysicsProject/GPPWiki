# SelfDualFixedLocus

*Module `GppVerify/Analysis/SelfDualFixedLocus.lean` · topic Analysis · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Proves for general dimension d that the shadow partner equals the conjugate exactly on Re Δ=d/2, with d=1 and d=2 specializations, twin-lemma positivity on the fixed locus, neutrality off it, and self-duality of the Mellin weight exactly at σ=d/2.

## Why it matters

One lemma reconciles the d=1 critical line and the d=2 book convention as the same fixed locus.

## Provenance

- Label: `gpp-native-novel`
- Note: Fixed-locus framing is the programme's trunk statement (Daniel, 2026-12-11 per header); proved content is elementary complex algebra plus the stated pairing lemmas.
- Authors: Daniel Toupin / Golden Physics Project

## Citations

- Toupin, D. (2026-12-11), trunk direction cited in module header; arXiv/DOI unknown

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppSelfDual.shadow_shadow` (proved): `theorem shadow_shadow (d : ℝ) (Δ : ℂ) : shadow d (shadow d Δ) = Δ`
- `GppSelfDual.add_shadow` (proved): `theorem add_shadow (d : ℝ) (Δ : ℂ) : Δ + shadow d Δ = (d : ℂ)`
- `GppSelfDual.shadow_eq_self_iff` (proved): `theorem shadow_eq_self_iff {d : ℝ} {Δ : ℂ} : shadow d Δ = Δ ↔ Δ = (d : ℂ) / 2`
- `GppSelfDual.shadow_eq_conj_iff` (proved): `theorem shadow_eq_conj_iff {d : ℝ} {Δ : ℂ} : shadow d Δ = conj Δ ↔ Δ.re = d / 2`
- `GppSelfDual.shadow_one_eq_conj_iff` (proved): `theorem shadow_one_eq_conj_iff {Δ : ℂ} : shadow 1 Δ = conj Δ ↔ Δ.re = 1 / 2`
- `GppSelfDual.shadow_two_eq_conj_iff` (proved): `theorem shadow_two_eq_conj_iff {Δ : ℂ} : shadow 2 Δ = conj Δ ↔ Δ.re = 1`
- `GppSelfDual.norm_phi_eq_one_of_shadow_two` (proved): `theorem norm_phi_eq_one_of_shadow_two {Δ : ℂ} (h : shadow 2 Δ = conj Δ) : ‖GppLatticeShadowUnitary.phi Δ‖ = 1`
- `GppSelfDual.re_eq_half_of_eigen_pos` (proved): `theorem re_eq_half_of_eigen_pos {V : Type*} [AddCommGroup V] [Module ℂ V] (B : V →ₗ⋆[ℂ] V →ₗ[ℂ] ℂ) (D : V →ₗ[ℂ] V) (hD : ∀ v w, B (D v) w = B v (D w)) {v : V} {d : ℝ} {Δ : ℂ} (hv : D v = (Complex.I * (Δ - (d : ℂ) / 2)) • v) (hpos : B v v ≠ 0) : Δ.re = d / 2`
- `GppSelfDual.neutral_of_re_ne_half` (proved): `theorem neutral_of_re_ne_half {V : Type*} [AddCommGroup V] [Module ℂ V] (B : V →ₗ⋆[ℂ] V →ₗ[ℂ] ℂ) (D : V →ₗ[ℂ] V) (hD : ∀ v w, B (D v) w = B v (D w)) {v : V} {d : ℝ} {Δ : ℂ} (hv : D v = (Complex.I * (Δ - (d : ℂ) / 2)) • v) (hΔ : Δ.re ≠ d / 2) : B v v = 0`
- `GppSelfDual.mellin_weight_self_dual_iff` (proved): `theorem mellin_weight_self_dual_iff {d σ : ℝ} : (∀ x : ℝ, 0 < x → x ^ (2 * σ - d) = (1 / x) ^ (2 * σ - d)) ↔ σ = d / 2`

Declarations in module at pin: 11 (10 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
