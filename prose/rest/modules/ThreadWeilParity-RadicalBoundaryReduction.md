# RadicalBoundaryReduction

*Module `GppVerify/ThreadWeilParity/RadicalBoundaryReduction.lean` · topic ThreadWeilParity · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Proves the algebraic spine of the CCM/Weil boundary programme: radical annihilation identifies interior/exterior energies, and rank-one pole-channel subtraction is nonnegative exactly under the sharp trace inequality. Radical continuation and prime–Archimedean positivity are not constructed.

## Why it matters

It names the sharp trace estimate as the exact missing analytic input.

## Provenance

- Label: `gpp-formalization-known`
- Note: Finite/algebraic implications only, as header states.
- Authors: unknown (audit pending)

## Citations

- CCM/Weil boundary programme (primary citation unknown from source)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppWeilParity.interior_eq_exterior_of_radical` (proved): `theorem interior_eq_exterior_of_radical {V : Type*} [AddCommGroup V] (B : V → V → ℝ) (hadd : ∀ x y z, B (x + y) z = B x z + B y z) (hsymm : ∀ x y, B x y = B y x) {g h : V} (hg : B (g + h) g = 0) (hh : B (g + h) h = 0) : B g g = B h h`
- `GppWeilParity.rankOne_sub_nonneg_iff` (proved): `theorem rankOne_sub_nonneg_iff {V : Type*} (A : V → ℝ) (ell : V → ℝ) : (∀ x, 0 ≤ A x - (ell x) ^ 2 / 2) ↔ ∀ x, (ell x) ^ 2 ≤ 2 * A x`
- `GppWeilParity.sharp_trace_of_square_identity` (proved): `theorem sharp_trace_of_square_identity {energy square boundary : ℝ} (hsq : 0 ≤ square) (hid : square = energy - boundary ^ 2 / 2) : boundary ^ 2 ≤ 2 * energy`
- `GppWeilParity.boundary_factorization_closes_rankOne` (proved): `theorem boundary_factorization_closes_rankOne {V W : Type*} (A : V → ℝ) (K : W → ℝ) (ell : V → ℝ) (trace : W → ℝ) (T : V → W) (hdom : ∀ x, K (T x) ≤ A x) (htrace : ∀ y, (trace y) ^ 2 ≤ 2 * K y) (hcompat : ∀ x, ell x = trace (T x)) : ∀ x, 0 ≤ A x - (ell x) ^ 2 / 2`
- `GppWeilParity.boundary_factorization_trace_bound` (proved): `theorem boundary_factorization_trace_bound {V W : Type*} (A : V → ℝ) (K : W → ℝ) (ell : V → ℝ) (trace : W → ℝ) (T : V → W) (hdom : ∀ x, K (T x) ≤ A x) (htrace : ∀ y, (trace y) ^ 2 ≤ 2 * K y) (hcompat : ∀ x, ell x = trace (T x)) : ∀ x, (ell x) ^ 2 ≤ 2 * A x`
- `GppWeilParity.interior_nonneg_of_radical_exterior_nonneg` (proved): `theorem interior_nonneg_of_radical_exterior_nonneg {V : Type*} [AddCommGroup V] (B : V → V → ℝ) (hadd : ∀ x y z, B (x + y) z = B x z + B y z) (hsymm : ∀ x y, B x y = B y x) {g h : V} (hg : B (g + h) g = 0) (hh : B (g + h) h = 0) (hext : 0 ≤ B h h) : 0 ≤ B g g`
- `GppWeilParity.localized_nonneg_of_radical_extensions` (proved): `theorem localized_nonneg_of_radical_extensions {V : Type*} [AddCommGroup V] (B : V → V → ℝ) (hadd : ∀ x y z, B (x + y) z = B x z + B y z) (hsymm : ∀ x y, B x y = B y x) (hext : ∀ g : V, ∃ h : V, B (g + h) g = 0 ∧ B (g + h) h = 0 ∧ 0 ≤ B h h) : ∀ g : V, 0 ≤ B g g`
- `GppWeilParity.nonneg_of_arbitrarily_close_nonneg` (proved): `theorem nonneg_of_arbitrarily_close_nonneg {V : Type*} (q : V → ℝ) (happrox : ∀ x : V, ∀ ε : ℝ, 0 < ε → ∃ y : V, 0 ≤ q y ∧ |q x - q y| < ε) : ∀ x : V, 0 ≤ q x`
- `GppWeilParity.localized_nonneg_of_approximate_radical_extensions` (proved): `theorem localized_nonneg_of_approximate_radical_extensions {V : Type*} [AddCommGroup V] (B : V → V → ℝ) (hadd : ∀ x y z, B (x + y) z = B x z + B y z) (hsymm : ∀ x y, B x y = B y x) (happrox : ∀ g : V, ∀ ε : ℝ, 0 < ε → ∃ g' h : V, B (g' + h) g' = 0 ∧ B (g' + h) h = 0 ∧ 0 ≤ B h h ∧ |B g g - B g' g'| < ε) : ∀ g : V, 0 ≤ B g g`

Declarations in module at pin: 9 (9 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
