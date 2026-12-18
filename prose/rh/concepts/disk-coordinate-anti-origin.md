# Disk coordinate w = s/(1−s), the anti-origin, and the four hemispheres

**Provenance:** `definition-construction` (elementary β/w chart algebra, proved) + `gpp-native-novel` exposition (anti-origin, four hemispheres / two spheres — Daniel, 2026-12-18; no Lean module yet, labelled exposition in the article).

**Aliases / search terms:** w = s/(1−s), β = (s−1)/s, Cayley coordinate, unit circle, anti-origin, four hemispheres, two spheres


## What it says
The Cayley-type coordinate w = s/(1−s) (equivalently β = (s−1)/s = −1/w in the Lean modules) turns the critical line into the unit circle: |w| = 1 exactly when Re(s) = 1/2. The shadow involution s ↦ 1 − s becomes inversion w ↦ 1/w, exchanging the disk's interior and exterior, which are identical in content and exactly opposite in parity. The two singular points of the chart are s = 0, mapping to w = 0, and s = 1, mapping to w = ∞ — the origin and the anti-origin. Pulling the disk out by these two points gives four hemispheres forming two spheres: the economy is that neither sphere carries independent content, not that the pair reduces to one.

In this coordinate an off-line functional-equation pair is a contraction/expansion reciprocal pair: |β| < 1 exactly on Re(s) > 1/2, |β| > 1 exactly on Re(s) < 1/2, and reflection reciprocates the squared modulus. The critical line is the unitary boundary of the chart.

## Exact status in Lean
The β = (s−1)/s form is proved in `RiemannCayleyUnitarityBoundary` (`cayley_eq_one_iff`, `cayley_lt_one_iff`, `one_lt_cayley_iff`, `reflected_cayley_norm_sq_reciprocal`, and the exact defect `cayley_right_shift_defect`) and in `CayleyShadowAdjointBridge` (`beta_shadow_eq_inv`, which states that the shadow is inversion; and `beta_norm_one_of_critical`). The hemisphere/sphere formulation is Daniel's geometric statement of the same chart (2026-12-18); no Lean module named for hemispheres or the anti-origin exists in the pinned tree, so that part of this article is exposition of the coordinate, with the unit-circle facts above as its proved content.

## Key Lean names
- `GppRiemannCayleyUnitarityBoundary.cayleyNormSq`, `.cayley_eq_one_iff`, `.reflected_cayley_norm_sq_reciprocal`
- `GppCayleyShadowAdjointBridge.beta`, `.beta_shadow_eq_inv`, `.beta_norm_one_of_critical`, `.norm_one_of_inv_eq_conj`


## Citations

- Daniel Toupin (2026), *s = Δ: The Riemann CFT*. Its relation to this article is disk/hemisphere geometric framing. Unpublished GPP preprint (v12 at 2026-12-16 record); arXiv/DOI unknown — audit flag.

## Reading path
[Shadow involution](shadow-involution-fixed-line.md) → modules `RiemannCayleyUnitarityBoundary`, `CayleyShadowAdjointBridge` → [s = Δ](s-equals-delta.md).


---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
