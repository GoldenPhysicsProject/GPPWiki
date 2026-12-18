# RatFiniteAdeleRingHaar

*Module `GppVerify/Upstream/RatFiniteAdeleRingHaar.lean` · topic Upstream · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Shows the finite adele ring of ℚ is locally compact, the everywhere-integral adeles ∏_vℤ_v are compact and open, and defines Haar measure normalized to give that set measure 1. Depends only on Mathlib; written to be upstreamed.

## Why it matters

A normalized Haar measure is prerequisite for adelic L² and Tate-style arguments.

## Provenance

- Label: `gpp-formalization-known`
- Note: Standard adelic Haar normalization, formalized in Mathlib style.
- Authors: unknown (audit pending)

## Citations

- Mathlib, FiniteAdeleRing API (version unknown from source)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `Rat.FiniteAdeleRing.mem_adicCompletionIntegers_iff` (proved): `theorem mem_adicCompletionIntegers_iff (x : v.adicCompletion ℚ) : x ∈ v.adicCompletionIntegers ℚ ↔ ‖adicCompletion.padicEquiv v x‖ ≤ 1`
- `Rat.FiniteAdeleRing.exists_pow_mul_mem_adicCompletionIntegers` (proved): `theorem exists_pow_mul_mem_adicCompletionIntegers (x : v.adicCompletion ℚ) : ∃ k : ℕ, ((primesEquiv v : ℕ) : v.adicCompletion ℚ) ^ k * x ∈ v.adicCompletionIntegers ℚ`
- `Rat.FiniteAdeleRing.isCompact_adicCompletionIntegers` (proved): `theorem isCompact_adicCompletionIntegers : IsCompact (v.adicCompletionIntegers ℚ : Set (v.adicCompletion ℚ))`
- `Rat.FiniteAdeleRing.isOpen_integralAdeles` (proved): `theorem isOpen_integralAdeles : IsOpen integralAdeles`
- `Rat.FiniteAdeleRing.isCompact_integralAdeles` (proved): `theorem isCompact_integralAdeles : IsCompact integralAdeles`
- `Rat.FiniteAdeleRing.zero_mem_integralAdeles` (proved): `theorem zero_mem_integralAdeles : (0 : FiniteAdeleRing ℤ ℚ) ∈ integralAdeles`
- `Rat.FiniteAdeleRing.exists_nat_mul_mem_integralAdeles` (proved): `theorem exists_nat_mul_mem_integralAdeles (f : FiniteAdeleRing ℤ ℚ) : ∃ N : ℕ, 0 < N ∧ ∀ v, (N : v.adicCompletion ℚ) * f v ∈ v.adicCompletionIntegers ℚ`
- `Rat.FiniteAdeleRing.haar_integralAdeles` (proved): `theorem haar_integralAdeles : haar integralAdeles = 1`

Declarations in module at pin: 22 (8 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
