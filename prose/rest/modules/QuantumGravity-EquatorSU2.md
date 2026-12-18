# EquatorSU2

*Module `GppVerify/QuantumGravity/EquatorSU2.lean` · topic QuantumGravity · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Builds a finite su(2) ladder representation on equator modes H_N=span{e^{ikφ}:0≤k<N}, with commutation relations, invariance, Casimir value, and adjointness for the binomial-weighted metric.

## Why it matters

It tests the equator idea in a finite representation where every relation is checkable.

## Provenance

- Label: `gpp-formalization-known`
- Note: Finite model of Daniel's equator hypothesis; representation theory is classical.
- Authors: Daniel Toupin / Golden Physics Project, with Codex and Claude Code assistance (module header)

## Citations

- Toupin, D. (2026), Holographic Chain paper (March 2026, cited in module header); arXiv/DOI unknown
- Codex (2026), GPP-bridge PR #11 comment 6392046099 (statement source)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppEquatorSU2.comm_HE` (proved): `theorem comm_HE (c : ℕ → K) (k : ℕ) : H N (E c) k - E (H N c) k = 2 * E c k`
- `GppEquatorSU2.comm_HF` (proved): `theorem comm_HF (c : ℕ → K) (k : ℕ) : H N (F N c) k - F N (H N c) k = -2 * F N c k`
- `GppEquatorSU2.comm_EF` (proved): `theorem comm_EF (c : ℕ → K) (k : ℕ) : E (F N c) k - F N (E c) k = H N c k`
- `GppEquatorSU2.E_preserves` (proved): `theorem E_preserves {c : ℕ → K} (hc : InHN N c) : InHN N (E c)`
- `GppEquatorSU2.H_preserves` (proved): `theorem H_preserves {c : ℕ → K} (hc : InHN N c) : InHN N (H N c)`
- `GppEquatorSU2.F_preserves` (proved): `theorem F_preserves {c : ℕ → K} (hc : InHN N c) : InHN N (F N c)`
- `GppEquatorSU2.casimir` (proved): `theorem casimir (c : ℕ → K) (k : ℕ) : H N (H N c) k + 2 * (E (F N c) k + F N (E c) k) = ((N : K) - 1) * ((N : K) + 1) * c k`
- `GppEquatorSU2.detailed_balance` (proved): `theorem detailed_balance {N k : ℕ} (hk : k + 1 < N) : w (L := L) N k * ((k : L) + 1) = w N (k + 1) * ((N : L) - (k + 1))`
- `GppEquatorSU2.adjoint` (proved): `theorem adjoint {N : ℕ} {c d : ℕ → L} (hc : InHN N c) : ∑ k ∈ range N, w N k * E c k * d k = ∑ k ∈ range N, w N k * c k * F N d k`

Declarations in module at pin: 14 (9 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
