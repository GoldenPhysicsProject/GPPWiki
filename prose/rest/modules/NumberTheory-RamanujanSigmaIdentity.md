# RamanujanSigmaIdentity

*Module `GppVerify/NumberTheory/RamanujanSigmaIdentity.lean` · topic NumberTheory · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Proves Ramanujan's identity Σₙ|σ_{2iλ}(n)|²n^{−w}=ζ(w)²ζ(w+2iλ)ζ(w−2iλ)/ζ(2w) for real λ and Re w>1, defining the complex-exponent divisor sum Mathlib lacks.

## Why it matters

It is a mean-square divisor identity linking shifted zeta values.

## Provenance

- Label: `classical-transcribed`
- Note: Classical identity (Titchmarsh (1.3.3) per header), formalized from Mathlib Euler products.
- Authors: unknown (audit pending)

## Citations

- Ramanujan, S. (year unknown), identity as in Titchmarsh, equation (1.3.3) (title/year unknown from source)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppRamanujan.cpowAF_apply` (proved): `theorem cpowAF_apply (a : ℂ) {n : ℕ} (hn : n ≠ 0) : cpowAF a n = (n : ℂ) ^ a`
- `GppRamanujan.isMultiplicative_cpowAF` (proved): `theorem isMultiplicative_cpowAF (a : ℂ) : (cpowAF a).IsMultiplicative`
- `GppRamanujan.csigma_eq` (proved): `theorem csigma_eq (a : ℂ) (n : ℕ) : csigma a n = (((ArithmeticFunction.zeta : ArithmeticFunction ℕ) : ArithmeticFunction ℂ) * cpowAF a) n`
- `GppRamanujan.csigma_multiplicative` (proved): `theorem csigma_multiplicative (a : ℂ) {m n : ℕ} (h : m.Coprime n) : csigma a (m * n) = csigma a m * csigma a n`
- `GppRamanujan.csigma_prime_pow` (proved): `theorem csigma_prime_pow (a : ℂ) {p : ℕ} (hp : p.Prime) (k : ℕ) : csigma a (p ^ k) = ∑ i ∈ Finset.range (k + 1), ((p : ℂ) ^ a) ^ i`
- `GppRamanujan.norm_gs_le` (proved): `theorem norm_gs_le {A : ℂ} (hA : ‖A‖ ≤ 1) (k : ℕ) : ‖gs A k‖ ≤ k + 1`
- `GppRamanujan.gen_rec` (proved): `theorem gen_rec {u r : ℕ → ℂ} {c x : ℂ} (hu : Summable fun k => u k * x ^ k) (hr : Summable fun k => r k * x ^ k) (h0 : u 0 = r 0) (hs : ∀ k, u (k + 1) = c * u k + r (k + 1)) : (1 - c * x) * ∑' k, u k * x ^ k = ∑' k, r k * x ^ k`
- `GppRamanujan.one_sub_ne_zero` (proved): `theorem one_sub_ne_zero {z : ℂ} (hz : ‖z‖ < 1) : 1 - z ≠ 0`
- `GppRamanujan.summable_poly_geom` (proved): `theorem summable_poly_geom {f : ℕ → ℂ} {x : ℂ} (hx : ‖x‖ < 1) {C : ℝ} (hf : ∀ k : ℕ, ‖f k‖ ≤ C * ((k : ℝ) + 1) ^ 2) : Summable fun k => f k * x ^ k`
- `GppRamanujan.local_factor` (proved): `theorem local_factor {A B x : ℂ} (hA : ‖A‖ ≤ 1) (hB : ‖B‖ ≤ 1) (hx : ‖x‖ < 1) : HasSum (fun k => gs A k * gs B k * x ^ k) ((1 - A * B * x ^ 2) / ((1 - x) * (1 - A * x) * (1 - B * x) * (1 - A * B * x)))`
- `GppRamanujan.HN_mult` (proved): `theorem HN_mult : ∀ m, (HN m).IsMultiplicative | 0 => isMultiplicative_zeta | m + 1 => isMultiplicative_zeta.mul (HN_mult m)`
- `GppRamanujan.HN_succ_prime_pow` (proved): `theorem HN_succ_prime_pow (m : ℕ) {p : ℕ} (hp : p.Prime) (k : ℕ) : HN (m + 1) (p ^ k) = ∑ i ∈ Finset.range (k + 1), HN m (p ^ i)`
- `GppRamanujan.HN_zero_prime_pow` (proved): `theorem HN_zero_prime_pow {p : ℕ} (hp : p.Prime) (k : ℕ) : HN 0 (p ^ k) = 1`
- `GppRamanujan.HN_one_prime_pow` (proved): `theorem HN_one_prime_pow {p : ℕ} (hp : p.Prime) (k : ℕ) : HN 1 (p ^ k) = k + 1`

Declarations in module at pin: 41 (35 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
