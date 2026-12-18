# FiniteNoMasking

*Module `GppVerify/NoGo/FiniteNoMasking.lean` · topic NoGo · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Proves no finite family of on-line zero pairs can mask an off-axis quartet in the real-node Pick form: the total form is strictly negative on a two-dimensional weight family, so negative index stays at least 2.

## Why it matters

Finite on-line mass cannot hide an off-axis quartet's negative directions.

## Provenance

- Label: `falsifier-nogo`
- Note: GPP no-go result at finite Pick-form scope; does not by itself locate zeta zeros.
- Authors: Codex / Golden Physics Project

## Citations

- Codex (2026-10-11), GPP-bridge work/codex/2026-10-11_pick_real_node_resolvent_lean.md §K; PR #11

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppNoGo.FiniteNoMasking.E_pos` (proved): `lemma E_pos (γ : ℝ) {x : ℝ} (hx : 0 < x) : 0 < E γ x`
- `GppNoGo.FiniteNoMasking.pair_kernel` (proved): `lemma pair_kernel (γ : ℝ) {x y : ℝ} (hx : 0 < x) (hy : 0 < y) : (fPair γ x + fPair γ y) / (x + y) = 2 * (x * y + γ ^ 2) / (E γ x * E γ y)`
- `GppNoGo.FiniteNoMasking.Ktot_split` (proved): `lemma Ktot_split (h w : ℝ) (γ : Fin m → ℝ) (x y : ℝ) : Ktot h w γ x y = K h w x y + ∑ l, (fPair (γ l) x + fPair (γ l) y) / (x + y)`
- `GppNoGo.FiniteNoMasking.quartet_part` (proved): `lemma quartet_part {h w : ℝ} (hh : 0 < h) (hw : 0 ≤ w) (S : Finset ℝ) (hS : ∀ x ∈ S, 0 < x) (c : ℝ → ℝ) : ∑ x ∈ S, ∑ y ∈ S, c x * c y * K h w x y = 4 * Q h w (∑ x ∈ S, c x / D h w x) (∑ x ∈ S, c x / D h w x * x) (∑ x ∈ S, c x / D h w x * x ^ 2) (∑ x ∈ S, c x / D h w x * x ^ 3)`
- `GppNoGo.FiniteNoMasking.pair_part` (proved): `lemma pair_part (γ : ℝ) (S : Finset ℝ) (hS : ∀ x ∈ S, 0 < x) (c : ℝ → ℝ) : ∑ x ∈ S, ∑ y ∈ S, c x * c y * ((fPair γ x + fPair γ y) / (x + y)) = 2 * (γ ^ 2 * (∑ x ∈ S, c x / E γ x) ^ 2 + (∑ x ∈ S, c x * x / E γ x) ^ 2)`
- `GppNoGo.FiniteNoMasking.pick_eq` (proved): `theorem pick_eq {h w : ℝ} (hh : 0 < h) (hw : 0 ≤ w) (γ : Fin m → ℝ) (S : Finset ℝ) (hS : ∀ x ∈ S, 0 < x) (c : ℝ → ℝ) : ∑ x ∈ S, ∑ y ∈ S, c x * c y * Ktot h w γ x y = 4 * Q h w (∑ x ∈ S, c x * φ h w γ x (Sum.inl 0)) (∑ x ∈ S, c x * φ h w γ x (Sum.inl 1)) (∑ x ∈ S, c x * φ h w γ x (Sum.inl 2)) (∑ x ∈ S, c x * φ h w γ x (Sum.inl 3)) + ∑ l, 2 * (γ l ^ 2 * (∑ x ∈ S, c x * φ h w γ x (Sum.inr (l, 0))) ^ 2 + (∑ x ∈ S, c x * φ h w γ x (Sum.inr (l, 1))) ^ 2)`
- `GppNoGo.FiniteNoMasking.Dp_eval` (proved): `lemma Dp_eval (h w x : ℝ) : (Dp h w).eval x = D h w x`
- `GppNoGo.FiniteNoMasking.Ep_eval` (proved): `lemma Ep_eval (γ x : ℝ) : (Ep γ).eval x = E γ x`
- `GppNoGo.FiniteNoMasking.sum_idx` (proved): `lemma sum_idx (a : Idx m → ℝ) (v : Idx m → ℝ) : ∑ i, a i * v i = ∑ k : Fin 4, a (Sum.inl k) * v (Sum.inl k) + ∑ l : Fin m, (a (Sum.inr (l, 0)) * v (Sum.inr (l, 0)) + a (Sum.inr (l, 1)) * v (Sum.inr (l, 1)))`
- `GppNoGo.FiniteNoMasking.Ppoly_eval` (proved): `lemma Ppoly_eval {h w : ℝ} (hh : 0 < h) (hw : 0 ≤ w) (γ : Fin m → ℝ) (a : Idx m → ℝ) {x : ℝ} (hx : 0 < x) : (Ppoly h w γ a).eval x = (D h w x * ∏ l, E (γ l) x) * ∑ i, a i * φ h w γ x i`
- `GppNoGo.FiniteNoMasking.features_independent` (proved): `theorem features_independent {h w : ℝ} (hh : 0 < h) (hw : 0 < w) (γ : Fin m → ℝ) (hγ : ∀ l, γ l ≠ 0) (hinj : Function.Injective fun l => γ l ^ 2) (a : Idx m → ℝ) (ha : ∀ x, 0 < x → ∑ i, a i * φ h w γ x i = 0) : a = 0`
- `GppNoGo.FiniteNoMasking.span_top` (proved): `theorem span_top {h w : ℝ} (hh : 0 < h) (hw : 0 < w) (γ : Fin m → ℝ) (hγ : ∀ l, γ l ≠ 0) (hinj : Function.Injective fun l => γ l ^ 2) : Submodule.span ℝ (φ h w γ '' Set.Ioi 0) = ⊤`
- `GppNoGo.FiniteNoMasking.no_masking` (proved): `theorem no_masking {h w : ℝ} (hh : 0 < h) (hw : 0 < w) (γ : Fin m → ℝ) (hγ : ∀ l, γ l ≠ 0) (hinj : Function.Injective fun l => γ l ^ 2) : ∃ S : Finset ℝ, (∀ x ∈ S, 0 < x) ∧ ∃ c₁ c₂ : ℝ → ℝ, ∀ α β : ℝ, (α ≠ 0 ∨ β ≠ 0) → ∑ x ∈ S, ∑ y ∈ S, (α * c₁ x + β * c₂ x) * (α * c₁ y + β * c₂ y) * Ktot h w γ x y < 0`

Declarations in module at pin: 24 (13 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
