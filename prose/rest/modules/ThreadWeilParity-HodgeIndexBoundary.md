# HodgeIndexBoundary

*Module `GppVerify/ThreadWeilParity/HodgeIndexBoundary.lean` · topic ThreadWeilParity · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Formalizes the algebraic Hodge-index core: if every primitive vector (degree 0) has nonnegative energy, two independent negative directions cannot survive, and a quadratic degree lower bound is exactly what pole correction needs. No concrete CCM positivity is assumed or proved.

## Why it matters

It states the boundary positivity mechanism without inventing the geometry that would supply it.

## Provenance

- Label: `gpp-formalization-known`
- Note: Abstract linear-algebra form of CCM/Hodge-index interpretation; geometric surface not constructed.
- Authors: unknown (audit pending)

## Citations

- CCM/Hodge-index interpretation (primary citation unknown from source; CCM expansion unknown)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppWeilParity.negative_vector_has_nonzero_degree` (proved): `theorem negative_vector_has_nonzero_degree {V : Type*} [AddCommGroup V] [Module ℝ V] (degree : V →ₗ[ℝ] ℝ) (A : V → ℝ) (hprimitive : ∀ x, degree x = 0 → 0 ≤ A x) {x : V} (hx : A x < 0) : degree x ≠ 0`
- `GppWeilParity.degree_cross_combination_eq_zero` (proved): `theorem degree_cross_combination_eq_zero {V : Type*} [AddCommGroup V] [Module ℝ V] (degree : V →ₗ[ℝ] ℝ) (x y : V) : degree ((degree y) • x - (degree x) • y) = 0`
- `GppWeilParity.primitive_cross_combination_nonneg` (proved): `theorem primitive_cross_combination_nonneg {V : Type*} [AddCommGroup V] [Module ℝ V] (degree : V →ₗ[ℝ] ℝ) (A : V → ℝ) (hprimitive : ∀ x, degree x = 0 → 0 ≤ A x) (x y : V) : 0 ≤ A ((degree y) • x - (degree x) • y)`
- `GppWeilParity.completed_nonneg_of_hodgeIndexLowerBound` (proved): `theorem completed_nonneg_of_hodgeIndexLowerBound {V : Type*} [AddCommGroup V] [Module ℝ V] (degree : V →ₗ[ℝ] ℝ) (A : V → ℝ) (κ : ℝ) (hA : HodgeIndexLowerBound degree A κ) : ∀ x, 0 ≤ A x + κ * (degree x) ^ 2`
- `GppWeilParity.hodgeIndexLowerBound_of_completed_nonneg` (proved): `theorem hodgeIndexLowerBound_of_completed_nonneg {V : Type*} [AddCommGroup V] [Module ℝ V] (degree : V →ₗ[ℝ] ℝ) (A : V → ℝ) (κ : ℝ) (hQ : ∀ x, 0 ≤ A x + κ * (degree x) ^ 2) : HodgeIndexLowerBound degree A κ`
- `GppWeilParity.hodgeIndexLowerBound_iff_completed_nonneg` (proved): `theorem hodgeIndexLowerBound_iff_completed_nonneg {V : Type*} [AddCommGroup V] [Module ℝ V] (degree : V →ₗ[ℝ] ℝ) (A : V → ℝ) (κ : ℝ) : HodgeIndexLowerBound degree A κ ↔ ∀ x, 0 ≤ A x + κ * (degree x) ^ 2`
- `GppWeilParity.primitive_nonneg_of_hodgeIndexLowerBound` (proved): `theorem primitive_nonneg_of_hodgeIndexLowerBound {V : Type*} [AddCommGroup V] [Module ℝ V] (degree : V →ₗ[ℝ] ℝ) (A : V → ℝ) (κ : ℝ) (hA : HodgeIndexLowerBound degree A κ) {x : V} (hx : degree x = 0) : 0 ≤ A x`
- `GppWeilParity.completed_semibounded_of_hodge_defect` (proved): `theorem completed_semibounded_of_hodge_defect {V : Type*} [AddCommGroup V] [Module ℝ V] (degree : V →ₗ[ℝ] ℝ) (A : V → ℝ) (κ E : ℝ) (hA : ∀ x, -κ * (degree x) ^ 2 - E ≤ A x) : ∀ x, -E ≤ A x + κ * (degree x) ^ 2`

Declarations in module at pin: 9 (8 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
