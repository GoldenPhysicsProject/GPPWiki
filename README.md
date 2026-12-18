# GPPWiki

GPPWiki is the encyclopedia and dependency web for GPPVerify, the Lean 4
library of the Golden Physics Project. The encyclopedia carries an article
for every declaration and every module in the library, together with concept
articles, a searchable index, and a dependency graph, so that a reader can
find any statement in the library, read what it is and what it does, and
follow the declarations it depends on and the declarations that depend on
it. Every entry states its status exactly, and hypotheses, stubs, and open
propositions remain labelled as what they are.

The data in this repository are pinned at GPPVerify commit
`29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. At that commit the published
GPPVerify headline counts are 1,713 modules, 13,608 proved declarations,
52 stubs, and 0 axioms. The encyclopedia itself holds 18,388 declaration
entries across 1,714 module entries, because it also carries the root
module and every extracted proved declaration, including 323 theorems and
lemmas that the headline gate rule does not count because they are
attribute-prefixed, indented, private, or Unicode-initial. Both readings
are recorded in `data/index.json` and reconciled in
`extraction/data/counts.json`, and neither reading is silently substituted
for the other.

## Coverage

Of the 18,388 declaration entries, 18,177 are in the generated state, 37
are drafts, and 174 are prose-complete, and no entry is yet in the audited
state. The generated entries carry the exact statement, docstring, status,
module, dependencies, and dependents as extracted from the pinned source,
and the prose-complete and draft entries add a conceptual explanation of
what the declaration is and what it does. The largest remaining prose gap
is the RiemannHypothesis topic, where 11,287 of 11,334 entries are still
in the generated state.

Every entry carries a provenance label that states where the result comes
from, including a label for results that are native to the Golden Physics
Project and novel where the record supports that claim. The current
provenance counts are 35 gpp-native-novel, 74 gpp-formalization-known, 1
external-imported, 45 classical-transcribed, 4,417
definition-construction, 30 falsifier-nogo, 3 conjecture-open, 52 stub, 1
numerical-evidence, and 13,730 unclassified pending audit. Citation
coverage is 193 of 18,388 declarations carrying at least one citation,
with 226 citations in total, and module citation coverage is 38 of 1,714
modules carrying 55 citations in total. Citations are recorded only where
the source or the prose record supports them, and no bibliographic field
is invented to fill a gap. Five entries carry figures, and the per-topic
coverage is recorded in `entries/data/coverage.json`.

## The website

The repository root is the website, so that GitHub Pages can serve it
directly when the switch is made. The home page, article page, module
page, concept page, dependency graph page, and search page are the HTML
files at the root, the stylesheets, scripts, and figure images are under
`assets/`, the concept articles are under `concepts/`, and the interactive
simulations are under `simulations/`. The site loads split real data from
`data/`, where the manifest `data/index.json` records the pinned commit,
both count readings, the entry states, the provenance labels, the citation
coverage, and the topic files, and each topic has one entries file that an
article page loads on its own. The slim `data/search-index.json` carries
one record per entry for search, and `data/graph.json` is the module-level
dependency graph with 1,714 module nodes and 3,509 import edges, while the
declaration-level dependencies are recorded on each entry. The
`sample-data/` directory holds labelled sample data that the loader uses
only when no real manifest is present, and the `blueprint/` directory is a
placeholder that retains the blueprint path.

The simulations compute the actual mathematics they display, and each
simulation page states in complete sentences which claims are exact and
which are illustrative. No simulation is presented as a proof. The figures
under `figures/` are generated from the work itself where possible, each
figure carries a caption and alternative text in complete sentences, and
each figure is labelled exact or illustrative in the manifest
`figures/figures.json`.

The switch that would serve this encyclopedia at lean.goldenphysics.org
is prepared and has not been executed. The file `CNAME.example` records
the intended domain name, and there is deliberately no `CNAME` file in
this repository, no GitHub Pages source has been changed, and no DNS
record has been touched. The blueprint is retained under the `blueprint/`
path so that the existing blueprint addresses continue to resolve when the
switch is made.

## The Android app

The `android/` directory holds the Android app, which reads the same
generated encyclopedia data as the website and works offline. The
repository carries the app source, the coverage record, and the module
records, and it does not carry the two large regenerable bundled assets,
`android/app/src/main/assets/data/entries.json` and
`android/app/src/main/assets/data/graph.json`, because both are rebuilt
from the generated data at each extraction. The sync step that rebuilds
them is documented in `android/README.md`. Nothing in the Android scaffold
has been compiled yet, because the build machine has no Java, Gradle,
Kotlin, or Android SDK installed, and the first compile must check startup
time and memory on a real device.

## How the data are generated

The `extraction/` directory holds the extraction pipeline, which reads the
GPPVerify source at a pinned commit through the GitHub API and writes the
declaration records, module records, dependency graph, and counts. The
`entries/` directory holds the entry generator, its tests, its fixture,
the converted prose records under `entries/prose/`, and the coverage
record. The `prose/` directory holds the three prose batches with their
concept and module articles, together with the audit, style, and
integration notes. The `figures/` directory holds the figure generator,
the generated figure assets, and the figure manifest. The integration
note `INTEGRATION.md` records how the batches were merged, how the counts
were reconciled, and how the site and Android data were built and
verified.

Several large regenerable files are deliberately not carried in this
repository. The extraction cache, `extraction/data/declarations.json`, and
`extraction/data/graph.json` are regenerated by `extraction/extract.py`
at the pinned commit. The entries monolith `entries/data/entries.json` is
regenerated by the entry generator, and the split site data under `data/`
carry the same records in the form the website loads. The two large
Android assets named above are regenerated by the Android sync step.

## Regenerating everything

Regeneration runs in the following order, and each step reads the output
of the step before it. First, the extraction is run with
`python3 extraction/extract.py`, which resolves the GPPVerify commit,
fetches the source, and writes the extraction data. Second, the prose
batches are converted with `python3 entries/convert_prose_batches.py`,
which writes the keyed prose records under `entries/prose/`. Third, the
entries are generated with `python3 entries/generate_entries.py`, which
writes the entries monolith, the module entries, and the coverage record
under `entries/data/`, and the generator tests are run with
`python3 entries/test_generate_entries.py`. Fourth, the split site data
are built with `python3 scripts/build-split-data.py`, which writes the
manifest, topic files, search index, module records, coverage, graph, and
concepts under `data/`. Fifth, the figures are regenerated with
`python3 figures/make_figures.py --copy-to-site`, which writes the figure
assets and manifest and copies the images into `assets/figures/`. Sixth,
the Android assets are rebuilt by running `android/tools/sync-data.sh`,
which writes the slim entries file, the declaration graph, the module
records, and the coverage record into the app assets. The pinned commit
must be updated in the extraction counts and the site manifest whenever
the encyclopedia is regenerated at a newer GPPVerify commit, and the
counts in this README must be updated from the generated coverage record
at the same time.
