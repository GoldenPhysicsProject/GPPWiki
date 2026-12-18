# ContractedBianchi

*Module `GppVerify/GeneralRelativity/ContractedBianchi.lean` · topic GeneralRelativity · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Derives ∇^bR_{bν}=½∇_νR and divergence-freedom of the Einstein tensor from component symmetries, the second Bianchi identity as a hypothesis, and metric compatibility encoded in the contractions. No Levi-Civita connection is constructed.

## Why it matters

Divergence-freedom is what makes G=8πT compatible with ∇·T=0.

## Provenance

- Label: `classical-transcribed`
- Note: Classical identity; second Bianchi identity is assumed, as the header states.
- Authors: Daniel Toupin / Golden Physics Project, with Claude Code assistance

## Citations

- Bianchi identities (primary citation unknown from source)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppContractedBianchi.dRic_symm` (proved): `lemma dRic_symm (hgi : ∀ a c, gi a c = gi c a) (hpair : ∀ l a b c d, DR l a b c d = DR l c d a b) (l b d : ι) : dRic gi DR l b d = dRic gi DR l d b`
- `GppContractedBianchi.reorder` (proved): `lemma reorder (F : ι → ι → ι → ι → ℝ) : ∑ b, ∑ d, ∑ a, ∑ c, F b d a c = ∑ a, ∑ c, ∑ d, ∑ b, F b d a c`
- `GppContractedBianchi.twice_div_ricci` (proved): `theorem twice_div_ricci (hgi : ∀ a c, gi a c = gi c a) (h1 : ∀ l a b c d, DR l a b c d = -DR l b a c d) (h2 : ∀ l a b c d, DR l a b c d = -DR l a b d c) (hpair : ∀ l a b c d, DR l a b c d = DR l c d a b) (hB : ∀ l a b c d, DR l a b c d + DR a b l c d + DR b l a c d = 0) (l : ι) : dScal gi DR l = 2 * ∑ a, ∑ c, gi a c * dRic gi DR a c l`
- `GppContractedBianchi.divEinstein_eq_zero` (proved): `theorem divEinstein_eq_zero [DecidableEq ι] (hgi : ∀ a c, gi a c = gi c a) (hinv : gi * g = 1) (h1 : ∀ l a b c d, DR l a b c d = -DR l b a c d) (h2 : ∀ l a b c d, DR l a b c d = -DR l a b d c) (hpair : ∀ l a b c d, DR l a b c d = DR l c d a b) (hB : ∀ l a b c d, DR l a b c d + DR a b l c d + DR b l a c d = 0) (ν : ι) : divEinstein g gi DR ν = 0`

Declarations in module at pin: 7 (4 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
