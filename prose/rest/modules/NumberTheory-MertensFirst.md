# MertensFirst

*Module `GppVerify/NumberTheory/MertensFirst.lean` · topic NumberTheory · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Proves Mertens' first theorem in explicit form log N−1 ≤ Σ_{n≤N}Λ(n)/n ≤ log N+log 4+4 by elementary factorial/Chebyshev arguments, written to be upstreamable.

## Why it matters

Divergence of ΣΛ(n)/n is the input that turns local intensity bounds into global no-gos.

## Provenance

- Label: `classical-transcribed`
- Note: Classical theorem, new formalization; Mathlib lacked Mertens' theorems per header.
- Authors: unknown (audit pending)

## Citations

- Mertens' first theorem (primary citation unknown from source)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppMertens.log_factorial_eq` (proved): `theorem log_factorial_eq (N : ℕ) : Real.log (Nat.factorial N : ℕ) = ∑ d ∈ Ioc 0 N, Λ d * ((N / d : ℕ) : ℝ)`
- `GppMertens.log_factorial_le` (proved): `theorem log_factorial_le (N : ℕ) : Real.log (Nat.factorial N : ℕ) ≤ N * Real.log N`
- `GppMertens.log_factorial_ge` (proved): `theorem log_factorial_ge (N : ℕ) : N * Real.log N - N ≤ Real.log (Nat.factorial N : ℕ)`
- `GppMertens.frac_nonneg` (proved): `theorem frac_nonneg (N d : ℕ) : 0 ≤ frac N d`
- `GppMertens.frac_le_one` (proved): `theorem frac_le_one (N d : ℕ) : frac N d ≤ 1`
- `GppMertens.mul_sum_eq` (proved): `theorem mul_sum_eq (N : ℕ) : (N : ℝ) * ∑ d ∈ Ioc 0 N, Λ d / d = Real.log (Nat.factorial N : ℕ) + ∑ d ∈ Ioc 0 N, Λ d * frac N d`
- `GppMertens.sum_frac_nonneg` (proved): `theorem sum_frac_nonneg (N : ℕ) : 0 ≤ ∑ d ∈ Ioc 0 N, Λ d * frac N d`
- `GppMertens.sum_frac_le_psi` (proved): `theorem sum_frac_le_psi (N : ℕ) : ∑ d ∈ Ioc 0 N, Λ d * frac N d ≤ ψ N`
- `GppMertens.mertens_first` (proved): `theorem mertens_first (N : ℕ) (hN : 1 ≤ N) : Real.log N - 1 ≤ ∑ d ∈ Ioc 0 N, Λ d / d ∧ ∑ d ∈ Ioc 0 N, Λ d / d ≤ Real.log N + (Real.log 4 + 4)`
- `GppMertens.mertens_first_lower` (proved): `theorem mertens_first_lower (N : ℕ) (hN : 1 ≤ N) : Real.log N - 1 ≤ ∑ d ∈ Ioc 0 N, Λ d / d`
- `GppMertens.sum_vonMangoldt_div_unbounded` (proved): `theorem sum_vonMangoldt_div_unbounded (B : ℝ) : ∃ N : ℕ, 1 ≤ N ∧ B < ∑ d ∈ Ioc 0 N, Λ d / d`

Declarations in module at pin: 12 (11 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
