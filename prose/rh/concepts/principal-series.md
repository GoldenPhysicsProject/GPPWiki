# Principal series

**Provenance:** `gpp-formalization-known` (classical principal series / Casimir, GPP formalization; centred formulation from Codex's GPP notes — novelty audit flag).

**Aliases / search terms:** principal series, Δ = d/2 + iτ, Casimir detector, unitary representations, Re(Δ) = 1/2


## What it says
The principal series is the family of unitary representations lying on the fixed line of the shadow involution: Δ = d/2 + iτ. At d = 1 that is Re(s) = 1/2; at d = 2, Re(Δ) = 1. It is where the shadow partner and the complex conjugate coincide, where the conformal generators act as isometries, and where a reflection-positive theory's weights are forced to lie. The Casimir of the principal series is a detector of the line: for a self-dual L-function with centre c, C_ps = Δ(2−Δ) = 1 − (s−c)² is real and ≥ 1 exactly on Re(s) = c, and equals 1 + γ² on the line s = c + iγ.

## Exact status in Lean
`ConformalPrincipalSeries` defines the weight-Δ action of the one-dimensional conformal group (translations, dilations, Weyl inversion), proves the group relations for every Δ (`weyl_weyl`, `weyl_dil_weyl`, `modular_relation`), and proves the generators are L² isometries exactly on the principal series Re(Δ) = 1/2 (`dil_isometry`, `weyl_isometry_Ioi`, `weyl_isometry_Iio`, via `norm_cocycle_half`). `CenteredPrincipalSeries` proves the Casimir statements above (`psCasimir_eq`, `psCasimir_line`, `psCasimir_ge_one_iff`) and the off-axis quartet structure. The closing theorem `GppShadowTheory.principalSeries_of_shadowTheory` puts every weight of a reflection-positive shadow theory on Re = 1/2.

## Key Lean names
- `GppConformalGroup.weyl`, `.dilΔ`, `.trans`, `.dil_isometry`, `.weyl_isometry_Ioi`
- `GppCenteredPS.psCasimir`, `.psCasimir_ge_one_iff`, `.psCasimir_line`, `.reflect_iff`
- `GppShadowTheory.principalSeries_of_shadowTheory`


## Citations

- Sabrina Pasterski, Shu-Heng Shao (2017), *A Conformal Basis for Flat Space Amplitudes* — arXiv:1705.01027 — doi:10.1103/PhysRevD.96.065022 — https://arxiv.org/abs/1705.01027. Its relation to this article is principal series Δ=d/2+iν, blueprint §4.2. Cited in GPPVerify blueprint (principal series Δ=d/2+iν, §4.2, eqs. (4.7)–(4.9)).
- Codex (GPP seat) (2026), *2026-10-02_celestial_casimir_bulk_bridge.md §§1–2; 2026-10-03_universal_centered_principal_series.md; 2026-10-03_wall_krylov_shell_test.md §5 (GPP-bridge research/codex/)*. Its relation to this article is centred Casimir source notes.

## Reading path
[Shadow involution](shadow-involution-fixed-line.md) → modules `ConformalPrincipalSeries`, `CenteredPrincipalSeries` → [s = Δ](s-equals-delta.md).


---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
