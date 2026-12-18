# CompactModeSewing

*Module `GppVerify/Analysis/CompactModeSewing.lean` · topic Analysis · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Proves topology/algebra distinguishing compact character sectors from auxiliary continuous phases: continuous phases into totally disconnected targets are constant on connected domains, projection-commuting couplings have no cross blocks, and an explicit right inverse corrects prescribed moments. No idele quotient or RH is constructed.

## Why it matters

It keeps physical compact sectors and auxiliary phases from being conflated in sewing arguments.

## Provenance

- Label: `gpp-native-novel`
- Note: Motivated by Daniel's norm-one idele insight per header; proved content is topology/linear algebra at stated scope.
- Authors: Daniel Toupin / Golden Physics Project, with Codex assistance

## Citations

- Toupin, D. (year unknown), norm-one idele insight (module header); arXiv/DOI unknown

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppCompactModeSewing.phase_constant` (proved): `theorem phase_constant {X K : Type*} [TopologicalSpace X] [PreconnectedSpace X] [TopologicalSpace K] [TotallyDisconnectedSpace K] (phase : X → K) (hc : Continuous phase) (x y : X) : phase x = phase y`
- `GppCompactModeSewing.cross_block_zero` (proved): `theorem cross_block_zero {A : Type*} [Ring A] (P T : A) (hP : P * P = P) (hc : P * T = T * P) : P * T * (1 - P) = 0`
- `GppCompactModeSewing.cross_block_zero_reverse` (proved): `theorem cross_block_zero_reverse {A : Type*} [Ring A] (P T : A) (hP : P * P = P) (hc : P * T = T * P) : (1 - P) * T * P = 0`
- `GppCompactModeSewing.difference_idempotent` (proved): `theorem difference_idempotent {A : Type*} [Ring A] (P Q : A) (hP : P * P = P) (hQ : Q * Q = Q) (hPQ : P * Q = P) (hQP : Q * P = P) : (Q - P) * (Q - P) = Q - P`
- `GppCompactModeSewing.moment_correction` (proved): `theorem moment_correction {R E F : Type*} [Ring R] [AddCommGroup E] [Module R E] [AddCommGroup F] [Module R F] (M : E →ₗ[R] F) (S : F →ₗ[R] E) (hMS : ∀ y, M (S y) = y) (x : E) : M (x - S (M x)) = 0`
- `GppCompactModeSewing.inverse_coordinate_bound` (proved): `theorem inverse_coordinate_bound (a w : ℝ) (hw : 1 ≤ w) : a ^ 2 / w ^ 2 ≤ a ^ 2`
- `GppCompactModeSewing.scaled_odd_moment_lower` (proved): `theorem scaled_odd_moment_lower (a y : ℝ) (ha : 0 < a) : y ^ 2 ≤ (2 / a) * Real.sinh (a * y / 2) * y`

Declarations in module at pin: 7 (7 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
