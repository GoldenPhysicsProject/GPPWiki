# HermiteFourierIndefinite

*Module `GppVerify/NoGo/HermiteFourierIndefinite.lean` · topic NoGo · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Shows Fourier reflection is indefinite: the second Hermite function h₂(x)=(4πx²−1)e^{−πx²} satisfies 𝓕h₂=−h₂, so its Fourier pairing is −‖h₂‖²<0. K-compactness plus Fourier unitarity alone cannot supply positivity.

## Why it matters

It closes the hope that unitary Fourier reflection is itself a positive form.

## Provenance

- Label: `falsifier-nogo`
- Note: Exact Hermite computation; adelic tensor step is stated only, per header.
- Authors: Codex / Golden Physics Project

## Citations

- Codex (2026-10-12), GPP-bridge work/codex/2026-10-12_idelic_compact_K_peter_weyl_tate_os_sewing.md, no-go (2)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppNoGo.HermiteFourierIndefinite.integrable_fourier_smul` (proved): `lemma integrable_fourier_smul {f : ℝ → ℂ} (hf : Integrable f) (w : ℝ) : Integrable (fun v : ℝ => 𝐞 (-(v * w)) • f v)`
- `GppNoGo.HermiteFourierIndefinite.fourier_lin` (proved): `lemma fourier_lin {f₁ f₂ : ℝ → ℂ} (h₁ : Integrable f₁) (h₂ : Integrable f₂) (c : ℂ) (w : ℝ) : 𝓕 (fun x => c * f₁ x + f₂ x) w = c * 𝓕 f₁ w + 𝓕 f₂ w`
- `GppNoGo.HermiteFourierIndefinite.fourier_g` (proved): `lemma fourier_g : 𝓕 g = g`
- `GppNoGo.HermiteFourierIndefinite.hasDerivAt_g` (proved): `lemma hasDerivAt_g (x : ℝ) : HasDerivAt g (g1 x) x`
- `GppNoGo.HermiteFourierIndefinite.hasDerivAt_g1` (proved): `lemma hasDerivAt_g1 (x : ℝ) : HasDerivAt g1 (g2 x) x`
- `GppNoGo.HermiteFourierIndefinite.deriv_g` (proved): `lemma deriv_g : deriv g = g1`
- `GppNoGo.HermiteFourierIndefinite.deriv_g1` (proved): `lemma deriv_g1 : deriv g1 = g2`
- `GppNoGo.HermiteFourierIndefinite.integrable_g` (proved): `lemma integrable_g : Integrable g`
- `GppNoGo.HermiteFourierIndefinite.integrable_xg` (proved): `lemma integrable_xg : Integrable fun x : ℝ => (x : ℂ) * g x`
- `GppNoGo.HermiteFourierIndefinite.integrable_x2g` (proved): `lemma integrable_x2g : Integrable fun x : ℝ => (x : ℂ) ^ 2 * g x`
- `GppNoGo.HermiteFourierIndefinite.integrable_g1` (proved): `lemma integrable_g1 : Integrable g1`
- `GppNoGo.HermiteFourierIndefinite.integrable_g2` (proved): `lemma integrable_g2 : Integrable g2`
- `GppNoGo.HermiteFourierIndefinite.differentiable_g` (proved): `lemma differentiable_g : Differentiable ℝ g`
- `GppNoGo.HermiteFourierIndefinite.differentiable_g1` (proved): `lemma differentiable_g1 : Differentiable ℝ g1`

Declarations in module at pin: 23 (19 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
