# TwirlNotCollapse

*Module `GppVerify/NoGo/TwirlNotCollapse.lean` · topic NoGo · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Gives the exact U(1) counterexample showing gauge invariance of a state under twirling does not imply collapse onto singlets: ρ=|e₂⟩⟨e₂| is twirl-invariant while PρP=0. A correction to the source chapter's collapse derivation.

## Why it matters

Haar averaging a state and projecting onto singlets are different operations.

## Provenance

- Label: `falsifier-nogo`
- Note: Finite-dimensional counterexample; correction recorded in header.
- Authors: Codex / Golden Physics Project

## Citations

- Codex (2026-10-11), GPP-bridge work/codex/2026-10-11_arithmetic_prime_bulk_boundary_qft_mass_gap.md §E
- Toupin, D. (year unknown), On the Nature of Nature, Chapter 11 §§11.5–11.6 (corrected claim)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppNoGo.TwirlNotCollapse.twirl_rho` (proved): `theorem twirl_rho (θ : ℝ) : U θ * rho * (U θ)ᴴ = rho`
- `GppNoGo.TwirlNotCollapse.integral_exp_I` (proved): `lemma integral_exp_I : ∫ θ in (0 : ℝ)..2 * π, exp (θ * I) = 0`
- `GppNoGo.TwirlNotCollapse.singletProj_eq` (proved): `theorem singletProj_eq : singletProj = !![1, 0; 0, 0]`
- `GppNoGo.TwirlNotCollapse.collapse_fails` (proved): `theorem collapse_fails : (∀ θ : ℝ, U θ * rho * (U θ)ᴴ = rho) ∧ singletProj * rho * singletProj = 0 ∧ singletProj * rho * singletProj ≠ rho`

Declarations in module at pin: 7 (4 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
