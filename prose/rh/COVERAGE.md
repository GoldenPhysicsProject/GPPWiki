# Coverage — Conceptual prose batch 1: RiemannHypothesis / s = Δ (issues #2, #6)

## Pinned source
- Repo `GoldenPhysicsProject/GPPVerify`, branch `main`, commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (committer date 2026-12-18T04:19:29Z), fetched via GitHub API with the bridge PAT (curl `-K -`, token never printed).
- Tree at pin: 1,866 files, 1,720 Lean files; 990 under `GppVerify/RiemannHypothesis/`.
- Blueprint `blueprint/src/web.tex` fetched at the same pin (751,459 bytes; 3,136 `\lean{}` refs) and used as curated concept source, not duplicated.
- Parallel extraction lane output `~/workspace/gppwiki-build/extraction/data/declarations.json` was absent at run time, so flagship module files were fetched directly via the contents API.

## Delivered
- **7 concept articles** (`concepts/`): s = Δ; shadow involution/fixed line; disk coordinate w = s/(1−s) + anti-origin + 4 hemispheres/2 spheres; e_corr sewing identity (constant-weight refutation, operator weight, selector no-gos at exact scope); Weil form/positivity as corollary; principal series; prime sewing/screening onset log 2.
- **20 module articles** (`modules/`): RhOfSEqDelta, ShadowTheory, ConformalShadow, CayleyShadowAdjointBridge, RiemannCayleyUnitarityBoundary, CenteredPrincipalSeries, ConformalPrincipalSeries, EcorrNoConstantWeight, ConstantWeightObstruction, ECorrOperatorWeight, ECorrWeightUniqueness, ECorrSewingSelector, ECorrSelectorGrowth, ECorrEvenAnnihilator, ECorrPaleyWienerFalsifier, ECorrFinitePacketNoGo, SewingFormSpec, SewingAdjunctionIndependence, WeilPositivityCriterion, LatticeShadowPrimeDelay.
- **47 statement records** (`statements.json`), each `{name, module, statement (quoted from source), explanation, why_it_matters, entry_state: prose-complete}`, plus pinned commit at top level.

## Verification method
Each module file was fetched at the pinned commit; declaration names and signatures were extracted mechanically from the fetched text, and every statement record quotes that extracted signature. Concept-article Lean names were checked against the same extraction. Module purpose paragraphs are the modules' own doc headers; main-results lists are the extracted theorem signatures. No compile was run in this lane; green status is the tree's CI state at the pin, not re-verified here.

## Canon applied
s = Δ stated as not conditional, with the three adjoined items (finite-place unitary characters/Tate functionals; global compatibility; archimedean character trivial on ℝ>0) named as what remains to derive. RH statement credited to Alpöge (2026-11); GPP framed as the theory of why zeros are on the line. Hypotheses named in theorem statements; open items labelled open; selector no-gos stated at their exact scope (annihilator class, named conditions).

## Gaps / remains in topic
- The remaining ~970 modules under `RiemannHypothesis/` (Weil HRho checks, adelic, Cayley family, prime families, Haar family, etc.) have no articles yet; this batch covers the flagship s = Δ/e_corr spine only.
- Hemisphere/anti-origin geometry has no Lean module in the pinned tree (no `AntiOrigin`/`Hemisphere`/`Screening` files); that concept article's proved content is the β-coordinate unit-circle facts, with the geometry labelled exposition.
- `HaarPositivityWeil` and `AlternatingHarmonicLog2` were fetched and cited in concepts/statements but have no module article in this batch (20-module cap); first candidates for batch 2.
- Statement records cover 47 flagship declarations of the ~200 in the 20 modules; per-statement coverage of the rest awaits the extraction lane's `declarations.json` for keying.

## Provenance, citations, searchability (Daniel addition, 2026-12-18)

Schema (also embedded in `statements.json`): every statement record now carries `aliases[]`, `authors[]`, `citations[]` ({authors, year, title, arxiv, doi, url, relation}; null = unknown, never invented), `provenance_label`, `provenance_note`, `hypotheses[]` (named hypotheses in the statement; empty = unconditional as stated), and `audit_flags[]`. `explanation` = what it is; `why_it_matters` = what it does / why it matters; `hypotheses` completes the split. Citations list works other than the Lean module itself (given by `module` + pinned commit). Every concept/module article now opens with a **Provenance:** line and **Aliases / search terms:** line and closes with a **Citations** section before Reading path. Label policy: `gpp-native-novel` only where the record supports GPP origin (s = Δ framing as Daniel's, e_corr formulation, constant-weight refutation, selector no-gos, sewing specification/independence receipts); classical shadow/principal-series/Weil content labelled `gpp-formalization-known`/`classical-transcribed`; elementary chart and defined-object identities `definition-construction`; unsure cases conservative + audit flag. No `external-imported`, `stub`, or `unclassified-audit-pending` statement records in this batch (`external-imported` appears only as article-level context for Alpöge; `conjecture-open` only at article level / in hypotheses, since every statement record is a proved theorem, several conditional on open propositions named in `hypotheses`).

### Label coverage — statements (47)
- `gpp-native-novel`: 11
- `gpp-formalization-known`: 12
- `external-imported`: 0
- `classical-transcribed`: 1
- `definition-construction`: 12
- `falsifier-nogo`: 10
- `conjecture-open`: 0
- `stub`: 0
- `numerical-evidence`: 1
- `unclassified-audit-pending`: 0

### Label coverage — articles (27; multi-label, counts sum > 27)
- `gpp-native-novel`: 10 articles
- `gpp-formalization-known`: 8 articles
- `external-imported`: 1 articles
- `classical-transcribed`: 1 articles
- `definition-construction`: 6 articles
- `falsifier-nogo`: 11 articles
- `conjecture-open`: 7 articles
- `stub`: 0 articles
- `numerical-evidence`: 3 articles
- `unclassified-audit-pending`: 0 articles

### Citation coverage
- Statements with ≥1 citation: 42/47; with ≥1 external (non-GPP) citation: 15/47; total citation entries: 54. Statements with no citation: 5 (elementary Cayley-chart algebra ×4, alternating-harmonic classical series ×1 — each audit-flagged in its record).
- Articles with ≥1 citation: 26/27; total article citation entries: 42. Article with none: `modules/RiemannCayleyUnitarityBoundary.md` (audit-flagged in its Citations section).
- Verified bibliographic anchors: Pasterski–Shao arXiv:1705.01027 / doi:10.1103/PhysRevD.96.065022 (blueprint §4.2 principal-series citation, title/year/DOI web-verified 2026-12-18); Weil 1952; Bombieri 2000; Tate 1950 (web-verified); Yakaboylu arXiv:2408.15135 + title from blueprint/module record; Daniel Toupin, *s = Δ: The Riemann CFT* (2026, v12 unpublished per GPP record).

### Audit-flag list
- Bibliographic unknowns (labelled unknown in records, never invented): GPP paper arXiv/DOI; Alpöge RH proof title/arXiv/DOI (external, Nov 2026 per record); Yakaboylu year and version (module cites arXiv:2408.15135v14, blueprint also v15); Mathlib `RiemannHypothesis` target not separately cited (record 0).
- Novelty audits (conservative label applied): centred Casimir formulation (Codex notes — may be GPP-native); β shadow=adjoint iff (interpretation vs elementary algebra); `eCorrWeight_rhoBar` (formulation vs definitional unfolding); even-representative symmetrization; Qspec two-faces identity; general-involution Weil mechanism lemma; lattice delay split (GPP celestial framing vs classical Eisenstein theory).
- Missing classical sources (no citation invented): Mellin reflection source; Cayley-chart classical source; SL₂(ℤ) Eisenstein source; alternating-harmonic series / Mathlib provenance.
- Per-record flags: 20/47 statement records carry `audit_flags` (see `statements.json`); article-level flags are in the Provenance lines of `concepts/principal-series.md`, `modules/CenteredPrincipalSeries.md`, `modules/CayleyShadowAdjointBridge.md`, `modules/LatticeShadowPrimeDelay.md`, `modules/RiemannCayleyUnitarityBoundary.md`.
