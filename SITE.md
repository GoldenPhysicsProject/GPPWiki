# GPPWiki site prototype

Static encyclopedia site for GPPVerify: an article per Lean statement, module,
and concept, the dependency web between them, reading paths, and full-text
search. Plain HTML/CSS/JS, **no build step**, servable by GitHub Pages as-is.
Dark theme by default with a light toggle; system serif for prose, mono for
Lean; gold `#D99A16` is used for lines and rules only, never body text.

Target home is the root of **lean.goldenphysics.org**, with the existing
blueprint retained under `/blueprint/`. Nothing in this prototype switches the
live domain or touches DNS/Pages settings — the switch steps at the bottom are
ready to execute later, on Daniel's word.

## View locally

```bash
cd ~/workspace/gppwiki-build/site
python3 -m http.server 8137
# open http://localhost:8137/
```

Serve over HTTP (not `file://`): pages fetch JSON from `data/` at runtime.

Pages to try: `index.html`, `article.html` (index) and
`article.html?slug=e-corr-sewing-identity`, `module.html` and
`module.html?name=GppVerify.Sewing.ECorr`, `concept.html` plus the static
`concepts/s-equals-delta.html`, `graph.html` (also `graph.html?focus=<slug>`),
`search.html?q=shadow`, `search.html?topic=Shadow%20and%20s%20%3D%20Δ`,
`search.html?q=minus%20zero` (alias search), `search.html?q=Alpöge`
(author/citation search), `search.html?provenance=gpp-native-novel`
(provenance browse), `search.html?q=shadow&status=open&provenance=conjecture-open`.
Header search is on every page: type to get live results, arrow keys + Enter
to navigate, `/` to focus from anywhere, Esc to close. Browse surfaces:
home reading paths, provenance index, topics, concepts, modules; the
statement index filters by topic, status, and provenance; the graph filters
by topic, module, status, and provenance.

## Structure

```
site/
  index.html            home: exact counts, reading paths, topic/concept/module index
  article.html          statement article (?slug=) / statement index (no slug)
  module.html           module article (?name=) / module index
  concept.html          concept index / data-driven concept article (?slug=)
  concepts/*.html       static concept articles (s = Δ; shadow involution & disk;
                        e_corr & sewing; blueprint & canon)
  graph.html            dependency web explorer (canvas force graph + node list)
  search.html           full search (?q=) and topic browse (?topic=)
  404.html              GitHub Pages 404
  assets/css/main.css   design system (dark/light, typography, gold rules)
  assets/figures/*.svg  generated static figures (see ../figures/README.md)
  assets/js/app.js      theme, tolerant data loader, header search
  assets/js/{home,article,module,concept,graph,search}.js
  data/                 RUNTIME data (fetched by the pages) — real data goes here
  sample-data/          pristine sample data (~30 illustrative entries)
  scripts/make-sample-data.py    regenerates sample-data/ and copies it to data/
  scripts/swap-in-real-data.sh   copies real generated data into data/
  blueprint/index.html  PLACEHOLDER only — never copy over the real blueprint
  CNAME.example         rename to CNAME only at switch time (see below)
  .nojekyll             serve files as-is on GitHub Pages
```

## Data contract

Pages fetch JSON at runtime from `data/`, falling back per-file to
`sample-data/` for anything missing. The loader (`assets/js/app.js`) is
shape-tolerant so the extraction/entries lanes' output drops in without code
changes. Files, in the form this prototype ships and prefers:

### `data/entries.json`
```json
{ "pinned_commit": "<GPPVerify commit>", "sample": false,
  "counts": { "modules": 0, "entries": 0, "proved": 0, "stub": 0, "open": 0, "topics": 0 },
  "entries": [ {
    "slug": "e-corr-sewing-identity",
    "name": "GppVerify.Sewing.sewingIdentity",
    "title": "The e_corr sewing identity",
    "kind": "theorem | definition | lemma | structure | …",
    "module": "GppVerify.Sewing.ECorr",
    "topic": "Sewing and e_corr",
    "statement": "theorem sewingIdentity …",
    "docstring": "…",
    "status": "proved | stub | open",
    "entry_state": "complete | stub | open",
    "explanation": "optional encyclopedia prose; blank = placeholder slot shown",
    "what_it_is": "optional 'What it is' section text",
    "what_it_does": "optional 'What it does' section text",
    "aliases": ["other names readers may search by"],
    "authors": ["credited authors / originators"],
    "citations": [ { "authors": ["…"], "year": 2026, "title": "…",
                     "arxiv": "…", "doi": "…", "url": "https://…",
                     "relation": "how this source relates to the entry" } ],
    "provenance_label": "see provenance table below",
    "provenance_note": "why the entry carries that label",
    "search_text": "optional producer-built full-text search string",
    "figures": [ { "id": "disk-coordinate", "kind": "diagram | plot | table | dependency-graph",
                   "title": "…", "caption": "complete sentences …",
                   "alt_text": "…", "src": "assets/figures/disk-coordinate.svg",
                   "source": "figures/make_figures.py", "pinned_commit": "…",
                   "data_basis": "…", "label": "exact coordinate diagram",
                   "table": { "columns": ["…"], "rows": [["…"]] } } ],
    "dependencies": ["<slug>", …],
    "dependents":   ["<slug>", …],
    "source_url": "https://github.com/GoldenPhysicsProject/GPPVerify/blob/<commit>/…",
    "pinned_commit": "<commit>"
  } ] }
```
A bare JSON array of entries is also accepted. Missing `slug` is derived from
`name`; missing `dependents` are rebuilt from other entries' `dependencies`;
`status` falls back to `entry_state` (`complete` → `proved`).

The newer fields are all optional and parsed defensively: `aliases`/`authors`
accept strings or `{name}` objects; citation `year` accepts a number or a
string, and arXiv/DOI/URL render as links only when present (non-HTTP URLs
are not linked); `what_it_is`/`what_it_does` also accept
`explanation_what`/`explanation_does` or an `explanation` object
`{what, does}`; provenance also accepts a `{label, note}` object. Search
indexes title, Lean name, aliases, authors, module, topic, status,
provenance (wire value and plain label), provenance note, docstring,
statement, explanation, citations, and `search_text`. Search and browse
filter by status and provenance; a filter on its own browses that set.

Entries, modules, and concepts may each carry `figures[]` records in the
schema documented in `../entries/README.md` under "Figures". The article,
module, and data-driven concept templates render each figure with its
title, caption in complete sentences, alt text, label, data basis, pinned
commit, and source; a `table` figure with table data renders as a text
table, and a figure missing a title, caption, or alt text is dropped
rather than shown half-labelled. Static figures remain labelled exact or
illustrative. Interactive simulations are a separate lane: where a
mechanism is genuinely explorable, a simulation computes the actual
mathematics for the reader to explore, and a simulation is never
presented as a proof. The first figures are generated by
`../figures/make_figures.py` (manifest `../figures/figures.json`) and
copied into `assets/figures/`; the disk, shadow, and four-hemispheres
figures are attached to the shadow-involution-and-disk concept, the
e_corr selector table to the e-corr-and-sewing concept, the dependency
graph to the s-equals-delta concept, and the counts-by-topic plot to the
blueprint-and-canon concept, in both `data/concepts.json` and the static
concept pages.

### Provenance labels

Every entry states where its result comes from. The wire value is stored in
`provenance_label`; readers see the plain-language label as a badge on the
article, in lists, and in search results, with `provenance_note` explaining
the assignment on the article page.

| `provenance_label` | Shown to readers |
|---|---|
| `gpp-native-novel` | GPP-native novel result |
| `gpp-formalization-known` | GPP formalization of a known result |
| `external-imported` | Imported from external work |
| `classical-transcribed` | Classical result, transcribed |
| `definition-construction` | Definition / construction |
| `falsifier-nogo` | Falsifier / no-go result |
| `conjecture-open` | Conjecture / open obligation |
| `stub` | Stub |
| `numerical-evidence` | Numerical evidence |
| `unclassified-audit-pending` | Unclassified — audit pending |

A missing or unknown label normalises to `unclassified-audit-pending`, never
to a guess: unaudited generated entries display that state plainly (dashed
badge, "generated entry — audit pending" on the article) rather than
appearing finished. `coverage.json` may carry `provenance_counts` keyed by
wire value; the site also counts the loaded entries itself.

### `data/module-entries.json`
```json
{ "pinned_commit": "…", "modules": [ {
  "name": "GppVerify.Sewing.ECorr", "slug": "gppverify-sewing-ecorr",
  "title": "ECorr", "topic": "Sewing and e_corr", "description": "…",
  "entries": ["<slug>", …], "figures": [ … ], "source_url": "…",
  "pinned_commit": "…" } ] }
```
If absent, modules are derived from the entries' `module` fields.

### `data/coverage.json`
```json
{ "pinned_commit": "…", "sample": false,
  "counts": { "modules": 0, "entries": 0, "proved": 0, "stub": 0, "open": 0, "topics": 0 },
  "topics": [ { "name": "…", "description": "…", "entries": 0 } ] }
```
Home-page counts are exact: producer counts from `coverage.json` /
`entries.json` win; anything not supplied is counted from the loaded entries.

### `data/graph.json` (optional)
`{ "nodes": [ {slug,title,kind,module,topic,status} ], "edges": [ {"source": "<dependency slug>", "target": "<dependent slug>"} ] }`.
If absent, the graph is derived from entry dependencies.

### `data/concepts.json`
`{ "concepts": [ { "slug", "title", "summary", "page": "concepts/….html" (optional),
"body": ["paragraph", …] (optional), "figures": [ … ] (optional),
"related": ["<entry slug>", …] } ] }`.
Concepts with a `page` use the static article; the rest render through
`concept.html?slug=…`.

**Sample data warning.** `sample-data/` (and the initial copy in `data/`) holds
32 illustrative entries, 12 modules, 43 edges. They demonstrate every page and
are labelled as sample in the footer of every page while loaded. They are not
extracted from GPPVerify and must not be published as the encyclopedia.
Sample provenance (labelled sample in every note): GPP-native novel 1 (the
identification-implies-RH implication, canon-supported), GPP formalization
of a known result 3, external-imported 1 (the Alpöge zeros-on-the-line
entry), classical-transcribed 2 (Haar, Schur), definition/construction 9,
falsifier/no-go 1, conjecture/open 8, stub 5, numerical-evidence 0 (no
sample entry is numerical evidence; the label is not faked),
unclassified-audit-pending 2. Sample citations are realistic in form and
marked as sample citations where the full reference belongs to the data
lane; no arXiv identifier is invented.

## Swapping in real data

```bash
cd ~/workspace/gppwiki-build/site
scripts/swap-in-real-data.sh
# defaults: entries lane ~/workspace/gppwiki-build/entries/data
#           extraction  ~/workspace/gppwiki-build/extraction/data
# or: scripts/swap-in-real-data.sh <extraction-data-dir> <entries-data-dir>
python3 -m http.server 8137   # re-check counts, an article, the graph, search
```

The script copies whichever of `entries.json`, `module-entries.json`,
`coverage.json`, `graph.json`, `concepts.json` exist (entries lane wins over
extraction). Supply at least entries + module-entries + coverage before
publishing: any file not supplied still falls back to sample data at runtime,
and the footer keeps showing the sample notice while `sample: true` data is
loaded. To restore the prototype state: `python3 scripts/make-sample-data.py`.

## Switch steps: lean.goldenphysics.org (execute later, on Daniel's word)

Prepared only — **do not execute** as part of this prototype. Current state to
preserve: the blueprint served at the root of lean.goldenphysics.org moves to
`/blueprint/`; the encyclopedia takes the root.

1. **Land real data** (above) and verify locally: exact counts match the
   generator's coverage, sample notice gone, graph and search sane.
2. **Assemble the publish tree** in the serving repo (GoldenPhysicsProject/
   GPPWiki or wherever Pages for the domain is sourced — confirm first):
   copy this `site/` tree to the publish root **except**
   `blueprint/index.html` (placeholder), `sample-data/`, `scripts/`, and
   `CNAME.example`. Place the existing blueprint build output under
   `blueprint/` so its current URLs become `lean.goldenphysics.org/blueprint/…`.
   Keep `.nojekyll`.
3. **CNAME**: rename `CNAME.example` to `CNAME` in the publish root (contents:
   `lean.goldenphysics.org`) — or keep the existing CNAME if the repo already
   carries one; there must be exactly one, at the root.
4. **Pages source**: in the repo's Settings → Pages, confirm the source branch
   and folder point at the publish tree assembled in step 2. If the domain's
   Pages site currently lives in a different repo, move the custom domain
   there only after the new tree is verified on the `*.github.io` URL.
5. **DNS** (only if the serving repo changes): point the `lean` record at the
   new Pages target per GitHub's custom-domain instructions (CNAME to
   `<owner>.github.io` for a subdomain). If the repo does not change, DNS does
   not change.
6. **Verify after the switch**: root serves the encyclopedia, `/blueprint/`
   serves the blueprint, HTTPS certificate reissued for the domain, counts and
   pinned commit correct, search and graph working, old blueprint deep links
   either redirected or accepted as moved under `/blueprint/`.
7. **Rollback**: revert the publish commit (and CNAME/Pages-source change if
   any); the blueprint returns to the root untouched, since it was only ever
   copied under `blueprint/`, never modified.

## Design notes

- Dark default, light toggle persisted in `localStorage`; respects neither
  theme with coloured body text — gold `#D99A16` appears only as rules,
  borders, badge dots, and graph strokes. On the light background gold is a
  rule colour, not a text colour; every meaning it carries is also carried
  by text. Secondary text (`--muted`, `--faint`) holds at least 4.5:1
  contrast on both themes' backgrounds and surfaces.
- Typography: system serif (Charter/Cambria/Georgia) for prose, system sans
  for labels and UI, mono for Lean names and statements. Headings balance,
  prose measure is capped, and copy is plain descriptive encyclopedia
  register throughout — no slogans or filler.
- Responsive to phone widths; header search is keyboard navigable
  (`/`, arrows, Enter, Esc) with a visible gold focus outline on every
  interactive element; `prefers-reduced-motion` stills the graph layout and
  CSS transitions; the graph has a list equivalent below the canvas.
- No external requests: no fonts, CDNs, or trackers. Everything is in-tree.

## Real data state (2026-12-18)

The site now loads split real data from `data/`, generated by
`scripts/build-split-data.py` from `entries/data/` at GPPVerify commit
`29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. The manifest
`data/index.json` records both count readings exactly: the encyclopedia
holds 18,388 declarations in 1,714 module entries including the root
module, with 13,931 proved declarations, 4,405 definitions, and 52
stubs, while the published GPPVerify headline counts 1,713 modules,
13,608 proved declarations, 52 stubs, and 0 axioms by the gate rule.
Entry states after the prose merge are 18,177 generated, 37 draft, 174
prose-complete, and 0 audited. The data are split by topic into
`data/entries-<topic>.json` files with a slim `data/search-index.json`,
and `data/graph.json` is the module-level import graph with 1,714 nodes
and 3,509 edges, because the declaration graph is recorded on each
entry as dependencies and dependents. The sample data remain in
`sample-data/` as the labelled fallback, and the loader uses them only
when no `data/index.json` manifest is present. No CNAME, Pages source,
or DNS change has been made, and the lean.goldenphysics.org switch
below remains prepared only.
