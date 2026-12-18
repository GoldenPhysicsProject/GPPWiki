# GPPWiki integration note

The encyclopedia data are pinned at GPPVerify commit
`29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. The extraction holds 18,388
declarations in 1,714 module entries including the root module, with
13,931 proved declarations, 4,405 definitions, and 52 stubs. The
published GPPVerify headline counts 1,713 modules, 13,608 proved
declarations, 52 stubs, and 0 axioms, because the headline excludes the
root module and counts proved declarations by the gate rule. The
difference of 323 proved declarations is reconciled in
`extraction/data/counts.json`: those declarations are attribute-prefixed,
indented, private, or Unicode-initial, and the gate rule does not count
them. Both readings are recorded in the site data manifest, and neither
is silently substituted for the other.

## Flagged texts corrected

The static shadow concept page stated that the shadow involution fixes
the line Re Δ = 1/2 point by point, and that statement was wrong. The
page now states that the involution fixes the line as a set, that the
point 1/2 + it is sent to the point 1/2 − it, and that the centre 1/2
alone is fixed pointwise. The sample shadow-fixed-line statement had the
same error in Lean form, and it now states the pairing of 1/2 + it with
1/2 − it, with the docstring and explanation stating the fixed-as-a-set
reading in complete sentences. The entries fixture carried the same
false statement, and it was corrected the same way, with its tests
regenerated and passing.

## Prose merge

The three prose batches were converted by
`entries/convert_prose_batches.py` into `entries/prose/<topic>.json`,
keyed by entry slug. Slugs were computed with the generator's own slug
logic, and every record was matched by declaration name against the
extraction. Three records named their declaration with a different
namespace than the extraction records, and those three names are aliased
explicitly in the converter after verification that the quoted
statements are the same declarations. The batch 2 free-text provenance
labels were normalized to the generator enum, and a label that stated a
result was conditional on a named open proposition keeps that statement
in its provenance note. Citations were structured without inventing any
bibliographic field: unknown years, titles, and identifiers stay null,
arXiv identifiers and DOIs were taken only from the recorded reference
text, and the original relation or reference text is preserved in the
citation `note` field, which the generator now validates and the site
and Android app render. A citation that was only an unknown placeholder
was not carried over as a citation, because counting it would inflate
citation coverage, and the gap is recorded in the provenance note
instead.

The audit markers state who checked what. Batches 1 and 2 were audited
by the GPPWiki audit lane, so their prose-complete records carry
`audited_by` "GPPWiki audit lane" with audit date 2026-12-18. Batch 3
states in its coverage note that every explanation was audited against
its quoted statement by the batch itself, so its prose-complete records
carry `audited_by` "batch self-audit" with the same date, which names
that weaker check exactly rather than presenting it as an independent
audit. That is the decision recorded here: batch 3 prose-complete
records are accepted on the strength of the stated self-audit, and the
marker says so on every record. Draft records stay draft and carry no
audit marker.

After the merge and regeneration, the entry states are 18,177
generated, 37 draft, 174 prose-complete, and 0 audited. The provenance
labels are 35 gpp-native-novel, 74 gpp-formalization-known, 1
external-imported, 45 classical-transcribed, 4,417
definition-construction, 30 falsifier-nogo, 3 conjecture-open, 52 stub,
1 numerical-evidence, and 13,730 unclassified-audit-pending. Citation
coverage is 193 of 18,388 declarations carrying at least one citation,
with 226 citations in total, and module citation coverage is 38 of
1,714 modules with 55 citations. Five entries carry figures. The
per-topic coverage is in `entries/data/coverage.json`, and the largest
remaining gaps are the RiemannHypothesis topic, where 11,287 of 11,334
entries are still generated, and provenance, where 13,730 entries are
still unclassified pending audit.

## Site data

The site loads split real data from `site/data/`. The manifest
`data/index.json` records the pinned commit, both count readings, entry
states, provenance labels, citation coverage, and the topic files. Each
topic has one `entries-<topic>.json` file with full entry records, and
an article page loads only its own topic file. The slim
`search-index.json` carries one record per entry with slug, name, title,
module, topic, status, provenance, kind, entry state, aliases, authors,
and search text truncated to 400 characters. The module records, the
coverage, and the concepts are separate files, and `graph.json` is the
module-level graph with 1,714 module nodes and 3,509 import edges,
because a declaration-level graph file would be far larger and the
declaration graph is already recorded on each entry as dependencies and
dependents. The loader falls back to the sample data when no manifest
is present, and the sample data remain labelled as sample wherever they
are loaded. Figures from the figures manifest are attached to the
relevant entries and concepts: the dependency graph to
`riemannHypothesis_of_s_eq_delta`, the constant-weight ratio table to
the ratio-separation obstruction, the shadow strip and disk coordinate
to the shadow entries and concept, and the counts plot and
four-hemispheres schematic to concept articles, because no single
declaration carries those claims.

Verification was run locally. The site was served over HTTP and the
home page, an article page, the data manifest, the search index, a topic
file, the shadow concept page, the graph page, and a search page all
returned HTTP 200. The loader and search code were run in Node against
the real split data: 18,388 entries, 1,714 modules, 4 concepts, and 20
topics loaded, the counts matched the coverage, a search for
`riemannHypothesis_of_s_eq_delta` returned that entry first, searches
for "anti-origin" and "minus zero" returned the shadow concept article
first, and loading the full entry returned its statement, its
prose-complete state, its two citations, its dependency figure, and its
six dependencies. The simulation core tests pass with all 100 numeric
checks.

## Android data

The Android app bundles real data. The entries monolith is over 50 MB,
so `android/tools/build-android-data.py` writes the slim shape the app
parses: search text truncated to 400 characters, blueprint references
dropped, and dependencies and dependents as slug lists. The bundled
assets are 33,499,739 bytes of entries, 4,704,092 bytes of declaration
graph edges, 1,120,003 bytes of modules, and 2,339 bytes of coverage.
The entries file compresses to 2,833,729 bytes, and Android compresses
assets in the APK by default, so the bundled size is sane. Parsing
still loads every entry at startup, and the first compile must check
startup time and memory on a real device. Nothing in the Android
scaffold has been compiled yet, because the build machine has no Java,
Gradle, Kotlin, or Android SDK installed.

## Repository layout decided

The repository root is the site, so that GitHub Pages can serve it
directly when the switch is made: `index.html` and the other pages at
the root, with `assets/`, `data/`, `sample-data/`, `concepts/`,
`simulations/`, `scripts/`, and the `blueprint/` placeholder retained.
The `extraction/`, `entries/`, `prose/`, `figures/`, and `android/`
directories sit beside the site. The extraction cache and the 23 MB
declarations file are excluded, because both are regenerated by
`extraction/extract.py` at the pinned commit, and the 53 MB entries
monolith is excluded because the split site data carry the same records
and the generator regenerates the monolith from the extraction and the
prose files. No CNAME file is set, no Pages source is changed, and no
DNS record is touched: the lean.goldenphysics.org switch is prepared
only, and it waits for Daniel's word.


## Round 2 prose completion (2026-12-18)

Seven parallel lanes completed conceptual prose for 447 records at the same
pinned GPPVerify commit: 360 previously generated declaration entries, all 37
remaining draft declaration entries audited and completed, and 50
RiemannHypothesis module entries, selected largest value first by recorded
dependents and module size. Every record was self-audited by its lane against
the exact statement or module contents and then validated by the coordinator
for slug existence, schema, provenance label, citation shape, complete
sentences, and the rule that s = \u0394 is never phrased as conditional; the audit
marker on each record names that check exactly. Eight author-only attributions
(Fujisaki, Suzuki, Tate, and P\u00f3lya named without year or title in the record)
were not counted as citations, and the attribution information was preserved
in the provenance notes instead. Three entries previously labelled
gpp-native-novel were downgraded to unclassified-audit-pending because the
record does not establish novelty, and no new novelty claim was made.

After round 2 the declaration entry states are 17,817 generated, 0 draft, 571
prose-complete, and 0 audited, and 50 of 1,714 module entries are
prose-complete. Provenance labels are 32 gpp-native-novel, 80
gpp-formalization-known, 1 external-imported, 45 classical-transcribed, 4,413
definition-construction, 30 falsifier-nogo, 6 conjecture-open, 52 stub, 1
numerical-evidence, and 13,728 unclassified-audit-pending. Citation coverage
is 204 of 18,388 declarations with 239 citations in total. Three new
interactive simulations were added under simulations/: the general-dimension
shadow, the prime sewing weight, and the finite Euler product, each computing
the actual mathematics, labelled with its exact scope, and never presented as
a proof. The lean.goldenphysics.org domain was not switched, and no Android
build was compiled in this round.
