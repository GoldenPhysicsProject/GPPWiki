# ZitterbewegungShadow

*Module `GppVerify/QuantumGravity/ZitterbewegungShadow.lean` · topic QuantumGravity · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Formalizes the exact arithmetic layer of the shadow-energy relation Ẽ=μ²/E, the splitting E−μ²/E, and the on-shell interference frequency 2E/ℏ. Physical identifications with Dirac components and mirror baryons are inputs, not conclusions.

## Why it matters

It shows which part of the Zitterbewegung claim is exact algebra and which part is physical identification.

## Provenance

- Label: `gpp-native-novel`
- Note: The shadow-energy framing is Daniel's; the proved content is real exp/log algebra and arithmetic, stated at that scope.
- Authors: Daniel Toupin / Golden Physics Project

## Citations

- Toupin, D. (year unknown), zitterbewegung_T_boundary_FINAL.tex, Proposition 'Zitterbewegung frequency from shadow symmetry'; arXiv/DOI unknown

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppZitter.shadow_energy_eq` (proved): `theorem shadow_energy_eq {E μ : ℝ} (hE : 0 < E) (hμ : 0 < μ) : μ * Real.exp (-(Real.log (E / μ))) = μ ^ 2 / E`
- `GppZitter.shadow_splitting` (proved): `theorem shadow_splitting {E μ : ℝ} (hE : 0 < E) (hμ : 0 < μ) : E - μ * Real.exp (-(Real.log (E / μ))) = E - μ ^ 2 / E`
- `GppZitter.shadow_splitting_onshell` (proved): `theorem shadow_splitting_onshell (E : ℝ) : E - E ^ 2 / E = 0`
- `GppZitter.shadow_frequency_onshell` (proved): `theorem shadow_frequency_onshell {E : ℝ} (hbar : ℝ) (hE : E ≠ 0) : (E + E ^ 2 / E) / hbar = 2 * E / hbar`
- `GppZitter.beat_frequency` (proved): `theorem beat_frequency {E hbar : ℝ} (hE : 0 < E) (hh : 0 < hbar) : |E / hbar - (-(E / hbar))| = 2 * E / hbar`
- `GppZitter.mirror_dm_bound` (proved): `theorem mirror_dm_bound {Ωdm Ωb Ωmirror : ℝ} (hb : 0 < Ωb) (hmirror : Ωmirror = Ωb) (hle : Ωmirror ≤ Ωdm) : 1 ≤ Ωdm / Ωb`
- `GppZitter.zitter_scale_frequency_product` (proved): `theorem zitter_scale_frequency_product {m c hbar : ℝ} (hm : m ≠ 0) (hc : c ≠ 0) (hh : hbar ≠ 0) : (hbar / (2 * m * c)) * (2 * m * c ^ 2 / hbar) = c`

Declarations in module at pin: 7 (7 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
