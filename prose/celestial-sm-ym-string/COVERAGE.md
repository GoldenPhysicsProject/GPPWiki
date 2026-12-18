# Coverage — prose batch 2 (CelestialHolography + StandardModel + YangMills + StringTheory)

Pinned source: GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (2026-12-18, merge PR #847), fetched
via the GitHub API (recursive tree, not truncated, 1899 entries; key module
files and `blueprint/src/web.tex` fetched at that ref). No
`extraction/data/declarations.json` existed in the workspace at start, so
topic listings and key modules were fetched directly. Directory README
counts are stale (CelestialHolography README says 329 files, StandardModel
132; tree counts below are the pinned-commit counts).

Issues: GPPWiki #2 (prototype flagship/s = Δ modules) and #6 (scale to every
module, then every statement) — this batch is conceptual prose toward both.

| Topic | Lean modules in directory | Concept articles | Module articles | Statement entries |
|---|---:|---:|---:|---:|
| CelestialHolography | 345 | 4 | 9 | 16 |
| StandardModel | 144 | 4 | 9 | 16 |
| YangMills | 6 | 3 | 6 | 16 |
| StringTheory | 9 | 3 | 9 | 16 |
| Total | 504 | 14 | 33 | 64 |

Every concept and module article carries a provenance line and citations
(primary authors, year, title, arXiv/DOI/reference where the source or
blueprint gives them; unknown fields labelled unknown, never invented).
Every statements.json record carries `provenance_label`, `citations[]`,
`hypotheses`, and `search_terms` in addition to name, explanation,
why_it_matters, entry_state, and the statement quoted from source for audit.

## Provenance label counts (statements.json)

| Label | Count |
|---|---:|
| GPP formalization of known result | 32 |
| GPP-native novel result | 3 |
| classical transcribed | 15 |
| conjecture/named open proposition | 5 |
| definition/construction | 2 |
| falsifier/no-go | 5 |
| stub | 2 |

Module-article provenance is mixed within several modules (e.g. stub plus
classical arithmetic in MassGap) and is stated per article rather than
forced into one label. Novelty labels are conservative: the three
GPP-native-novel-result statement entries (anomaly conjugacy lock x2,
Schur-complement certificate) are flagged for literature audit; no other
novelty is claimed.

## Verification

- All statement names and quoted statements were extracted from the pinned
  source files by script; the build fails if a named declaration is absent.
- Module/concept declaration names were cross-checked against the extracted
  declaration lists (subscripted names verified by grep in source).
- Canon checks: masses are nowhere claimed derived; finite/algebraic layers
  are stated as such; hypotheses (ShadowKernelIdentity, Hurwitz
  classification, Link 6, tempered bridge, carrier dimensions, quantized
  Kac–Moody level) are named; open items (Yang–Mills existence/gap,
  shadow-discontinuity identification) are labelled open/stub.
- StringTheory on main contains no Virasoro, Sugawara-construction, or
  Cardy-formula module (tree search: zero files); Sugawara appears only as
  rational formulas in YangMills/MassGap and Cardy only inside the
  zero-spin falsifier. Branch material was not described.

## Remaining gaps

- CelestialHolography: 345 modules, 9 covered. Uncovered clusters:
  Penrose/ambitwistor geometry, state sums and reconstruction, Fourier and
  shadow diamonds, arithmetic defect files beyond tempered principal
  series, googly/Grassmannian material, dispersion/sewing files.
- StandardModel: 144 modules, 9 covered. Uncovered: most CPT/orientation
  cluster, WhichWayForward family, charge-flip and relational-charge
  files beyond the finite toy, mass/orientation spectral files, prime
  family/Cartan files.
- YangMills: all 6 modules covered; statement entries are a selection
  (16) of the directory's declarations, not every declaration.
- StringTheory: all 9 modules covered; statement entries are a selection
  (16). No Virasoro/Sugawara/Cardy construction exists on main to cover.
- Blueprint chapters beyond the sections used here (sewing/dispersion
  detail) were used as concept source, not duplicated.
- Audit flags: literature novelty for the GPP-native labels (3 entries, 2 results); stale
  headers in DivisionAlgebras.lean (stub list) and ThreeGenerations.lean
  (comment naming a stub declaration absent at the pinned commit);
  citation years/titles labelled unknown where source gives none
  (Georgi–Glashow, Baez–Huerta, Boyle–Turok title, Parke–Taylor,
  Hurwitz/Albert/Urbanik–Wright titles, GPP manuscript years).
