# HaarSquareNotReflection

*Module `GppVerify/NoGo/HaarSquareNotReflection.lean` · topic NoGo · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Shows a Haar autocorrelation on ℤ is of positive type yet its reflected Hankel form can be negative, with transform zeros off the imaginary axis. 'Any Haar square' cannot be the missing arithmetic law; reflected positivity of the actual signed form is the needed statement.

## Why it matters

Positive type and reflection positivity are different conditions, and only the second is load-bearing.

## Provenance

- Label: `falsifier-nogo`
- Note: Counterexample at ℤ/finite-support scope.
- Authors: Codex / Golden Physics Project

## Citations

- Codex (2026), GPP-bridge PR #11 comment 6139438663 and work/codex/2026-10-13_haar_lc_affine_modular_os_criterion.md

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppNoGo.HaarSquareNotReflection.autocorr_posType` (proved): `theorem autocorr_posType (S : Finset ℤ) (u : ℤ → ℝ) (hu : ∀ k ∉ S, u k = 0) {N : ℕ} (p : Fin N → ℤ) (v : Fin N → ℝ) : 0 ≤ ∑ i, ∑ j, v i * v j * autocorr S u (p i - p j)`
- `GppNoGo.HaarSquareNotReflection.u_support` (proved): `theorem u_support (c : ℝ) : ∀ k ∉ ({0, 1} : Finset ℤ), u c k = 0`
- `GppNoGo.HaarSquareNotReflection.C_zero` (proved): `theorem C_zero (c : ℝ) : C c 0 = 1 + c ^ 2`
- `GppNoGo.HaarSquareNotReflection.C_one` (proved): `theorem C_one (c : ℝ) : C c 1 = c`
- `GppNoGo.HaarSquareNotReflection.C_two` (proved): `theorem C_two (c : ℝ) : C c 2 = 0`
- `GppNoGo.HaarSquareNotReflection.C_posType` (proved): `theorem C_posType (c : ℝ) {N : ℕ} (p : Fin N → ℤ) (v : Fin N → ℝ) : 0 ≤ ∑ i, ∑ j, v i * v j * C c (p i - p j)`
- `GppNoGo.HaarSquareNotReflection.hankel_witness` (proved): `theorem hankel_witness (c : ℝ) : c * c * C c 0 + 2 * (c * (-(1 + c ^ 2))) * C c 1 + (-(1 + c ^ 2)) * (-(1 + c ^ 2)) * C c 2 = -(c ^ 2 * (1 + c ^ 2))`
- `GppNoGo.HaarSquareNotReflection.hankel_neg` (proved): `theorem hankel_neg {c : ℝ} (hc : c ≠ 0) : c * c * C c 0 + 2 * (c * (-(1 + c ^ 2))) * C c 1 + (-(1 + c ^ 2)) * (-(1 + c ^ 2)) * C c 2 < 0`
- `GppNoGo.HaarSquareNotReflection.transform_factor` (proved): `theorem transform_factor (c : ℝ) (z : ℂ) : (1 + c ^ 2 : ℂ) + c * (Complex.exp z + Complex.exp (-z)) = (1 + c * Complex.exp z) * (1 + c * Complex.exp (-z))`
- `GppNoGo.HaarSquareNotReflection.transform_zero_off_axis` (proved): `theorem transform_zero_off_axis {c : ℝ} (hc : 0 < c) : 1 + (c : ℂ) * Complex.exp (-(Real.log c : ℂ) + Real.pi * Complex.I) = 0`
- `GppNoGo.HaarSquareNotReflection.off_axis` (proved): `theorem off_axis {c : ℝ} (hc : 0 < c) (hc1 : c ≠ 1) : (-(Real.log c : ℂ) + Real.pi * Complex.I).re ≠ 0`

Declarations in module at pin: 14 (11 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
