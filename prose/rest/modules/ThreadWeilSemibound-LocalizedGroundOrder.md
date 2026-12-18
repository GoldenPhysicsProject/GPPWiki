# LocalizedGroundOrder

*Module `GppVerify/ThreadWeilSemibound/LocalizedGroundOrder.lean` · topic ThreadWeilSemibound · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Abstracts Suzuki's localized ground energy λ_a as an antitone order object and proves: nesting forces antitonicity, uniform global lower bound is equivalent to λ bounded below, optimal constants agree, and unbounded-below forces λ_a→−∞.

## Why it matters

Local semiboundedness and global semiboundedness are the same statement, with no loss in the limit.

## Provenance

- Label: `gpp-formalization-known`
- Note: Order/filter formalization of Suzuki's Corollary 1.2 setup; analytic definition of λ_a is abstracted away.
- Authors: unknown (audit pending)

## Citations

- Suzuki (year/title unknown from source), localized ground energy, Corollary 1.2; formalization_queue item 1b12010b

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppWeilSemibound.lam_antitone_of_isGLB_of_nested` (proved): `theorem lam_antitone_of_isGLB_of_nested {S : ℝ → Set X} (hS : Monotone S) {R : X → ℝ} {lam : ℝ → ℝ} (hlam : ∀ a, IsGLB (R '' S a) (lam a)) : Antitone lam`
- `GppWeilSemibound.globalBound_iff_bddBelow_range_lam` (proved): `theorem globalBound_iff_bddBelow_range_lam {S : ℝ → Set X} {R : X → ℝ} {lam : ℝ → ℝ} (hlam : ∀ a, IsGLB (R '' S a) (lam a)) : (∃ C : ℝ, ∀ a, ∀ v ∈ S a, -C ≤ R v) ↔ BddBelow (Set.range lam)`
- `GppWeilSemibound.antitone_tendsto_atBot_of_not_bddBelow` (proved): `theorem antitone_tendsto_atBot_of_not_bddBelow {lam : ℝ → ℝ} (hanti : Antitone lam) (hunbdd : ¬BddBelow (Set.range lam)) : Tendsto lam atTop atBot`
- `GppWeilSemibound.tendsto_atBot_of_not_globalBound` (proved): `theorem tendsto_atBot_of_not_globalBound {S : ℝ → Set X} (hS : Monotone S) {R : X → ℝ} {lam : ℝ → ℝ} (hlam : ∀ a, IsGLB (R '' S a) (lam a)) (hnobound : ¬∃ C : ℝ, ∀ a, ∀ v ∈ S a, -C ≤ R v) : Tendsto lam atTop atBot`
- `GppWeilSemibound.lowerBounds_global_eq_lowerBounds_range_lam` (proved): `theorem lowerBounds_global_eq_lowerBounds_range_lam {S : ℝ → Set X} {R : X → ℝ} {lam : ℝ → ℝ} (hlam : ∀ a, IsGLB (R '' S a) (lam a)) : lowerBounds (R '' ⋃ a, S a) = lowerBounds (Set.range lam)`
- `GppWeilSemibound.isGLB_global_iff_isGLB_range_lam` (proved): `theorem isGLB_global_iff_isGLB_range_lam {S : ℝ → Set X} {R : X → ℝ} {lam : ℝ → ℝ} (hlam : ∀ a, IsGLB (R '' S a) (lam a)) (L : ℝ) : IsGLB (R '' ⋃ a, S a) L ↔ IsGLB (Set.range lam) L`
- `GppWeilSemibound.bddBelow_global_iff_bddBelow_range_lam` (proved): `theorem bddBelow_global_iff_bddBelow_range_lam {S : ℝ → Set X} {R : X → ℝ} {lam : ℝ → ℝ} (hlam : ∀ a, IsGLB (R '' S a) (lam a)) : BddBelow (R '' ⋃ a, S a) ↔ BddBelow (Set.range lam)`
- `GppWeilSemibound.lam_tendsto_atBot_or_tendsto_ciInf` (proved): `theorem lam_tendsto_atBot_or_tendsto_ciInf {lam : ℝ → ℝ} (hanti : Antitone lam) : Tendsto lam atTop atBot ∨ Tendsto lam atTop (nhds (⨅ a, lam a))`
- `GppWeilSemibound.lam_tendsto_globalGround` (proved): `theorem lam_tendsto_globalGround {S : ℝ → Set X} (hS : Monotone S) {R : X → ℝ} {lam : ℝ → ℝ} (hlam : ∀ a, IsGLB (R '' S a) (lam a)) {L : ℝ} (hL : IsGLB (R '' ⋃ a, S a) L) : Tendsto lam atTop (nhds L)`

Declarations in module at pin: 9 (9 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
