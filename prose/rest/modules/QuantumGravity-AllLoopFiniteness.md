# AllLoopFiniteness

*Module `GppVerify/QuantumGravity/AllLoopFiniteness.lean` · topic QuantumGravity · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Bounds the ladder convolution 𝓜_L of the spectral weight P(λ)=πλ/sinh(πλ) by 0<𝓜_L≤(1/8)^L, encoding the chain convolution recursively in ℝ≥0∞ so Tonelli applies unconditionally. This is a statement about the convolution integral, not about a physical loop amplitude.

## Why it matters

Geometric decay in the number of rungs is the finiteness mechanism for the ladder family.

## Provenance

- Label: `gpp-native-novel`
- Note: Spectral weight and ladder bound are presented as GPP results in the source; independent priority audit pending.
- Authors: Daniel Toupin / Golden Physics Project

## Citations

- Toupin, D. (2026), The Spectral Weight πλ/sinh πλ (cited in module header); arXiv/DOI unknown

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppAllLoopFiniteness.P_le_one` (proved): `theorem P_le_one {x : ℝ} (hx : 0 ≤ x) : P x ≤ 1`
- `GppAllLoopFiniteness.P_pos` (proved): `theorem P_pos {x : ℝ} (hx : 0 < x) : 0 < P x`
- `GppAllLoopFiniteness.P_nonneg` (proved): `theorem P_nonneg {x : ℝ} (hx : 0 ≤ x) : 0 ≤ P x`
- `GppAllLoopFiniteness.P_measurable` (proved): `theorem P_measurable : Measurable P`
- `GppAllLoopFiniteness.integral_P_eq` (proved): `theorem integral_P_eq : ∫ lam in Ioi (0:ℝ), P lam = π / 4`
- `GppAllLoopFiniteness.Pe_le_one` (proved): `theorem Pe_le_one {x : ℝ} (hx : 0 ≤ x) : Pe x ≤ 1`
- `GppAllLoopFiniteness.Pe_pos` (proved): `theorem Pe_pos {x : ℝ} (hx : 0 < x) : 0 < Pe x`
- `GppAllLoopFiniteness.Pe_ne_top` (proved): `theorem Pe_ne_top (x : ℝ) : Pe x ≠ ⊤`
- `GppAllLoopFiniteness.Pe_measurable` (proved): `theorem Pe_measurable : Measurable Pe`
- `GppAllLoopFiniteness.integrable_P` (proved): `theorem integrable_P : IntegrableOn P (Ioi (0:ℝ))`
- `GppAllLoopFiniteness.lintegral_Pe_eq` (proved): `theorem lintegral_Pe_eq : ∫⁻ lam in Ioi (0:ℝ), Pe lam = ENNReal.ofReal (π / 4)`
- `GppAllLoopFiniteness.measurable_abs_sub_const` (proved): `theorem measurable_abs_sub_const (c : ℝ) : Measurable (fun x : ℝ => |x - c|)`
- `GppAllLoopFiniteness.K_measurable` (proved): `theorem K_measurable : ∀ n, Measurable (K n) | 0 => Pe_measurable | (n+1) => by have hjoint : Measurable (fun p : ℝ × ℝ => K n p.2 * Pe (|p.2 - p.1|))`
- `GppAllLoopFiniteness.K_pos` (proved): `theorem K_pos : ∀ n {lam : ℝ}, 0 < lam → 0 < K n lam | 0, lam, hlam => Pe_pos hlam | (n+1), lam, hlam => by have hPe : 0 < Pe lam`

Declarations in module at pin: 20 (17 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
