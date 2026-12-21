# GPPWiki entry generator

Generates one encyclopedia entry record for **every** declaration and **every**
module in GPPVerify, from the extraction lane's JSON. This is the complete,
machine-generated layer of the encyclopedia: every entry exists and is
labelled exactly (`generated` / `draft` / `prose-complete` / `audited`)
before any prose batch touches it, so coverage is never a matter of which entries
someone remembered to write.

Canon, applied here: an entry asserts no more than its statement proves.
Generated records carry the statement, docstring and status exactly as
extracted; the title is a plain-language restatement of the name, not a
summary of the result. Hypotheses stay named in the statement, stubs and
open propositions stay labelled as such, and the identity s = Δ is not
phrased as conditional — what can be open is a particular derivation or
package, recorded as an `open` entry. All counts are computed from the
records; none are hand-typed.

Everything in the encyclopedia is searchable and findable, with a
conceptual explanation of what it is and what it does, citations to the
work it comes from (GPP's or others'), and an explicit provenance label —
including `gpp-native-novel` where, and only where, the record supports
novelty. Two rules guard that layer: **never invent a citation** (citations
come only from extraction records or prose files, shape-validated, with a
real identifying title/arXiv/DOI/URL), and **novelty is claimed only
where the record supports it** (the generator never auto-claims
`gpp-native-novel`; un-audited entries state their place in GPPVerify positively, with the classification standing in the coverage record).

## Running

```sh
cd entries
python3 generate_entries.py                 # ../extraction/data -> data/
python3 generate_entries.py <data-dir> --out-dir <dir>
python3 generate_entries.py --pinned <sha>  # override counts.json pin
python3 generate_entries.py --no-prose      # ignore prose/, all generated
```

Defaults: input `../extraction/data`, output `entries/data/`, prose
`entries/prose/` if that directory exists. Output is deterministic (sorted,
no timestamps): the pinned commit in `coverage.json` is the version of
record. Files are written atomically, and only after all validation passes —
a failed run writes nothing.

## Input (extraction lane)

`declarations.json` — list of records (a wrapper object with a
`declarations` list, or a name→record mapping, is also accepted):

| field | meaning |
|---|---|
| `name` | fully qualified declaration name |
| `kind` | e.g. `theorem`, `def`, `structure`, `instance` |
| `module` | fully qualified module name |
| `file` | path relative to `GppVerify/` (a leading `GppVerify/` is stripped) |
| `line` | 1-based line of the declaration |
| `statement` | statement text as extracted |
| `docstring` | docstring text or `null` |
| `status` | `proved` / `stub` / `open` / `definition` |
| `dependencies` | names this declaration depends on |

`modules.json` — list of `{module, file, imports[], declaration_count,
proved_count, stub_count}`. Optional: modules referenced by declarations
but missing here get a synthesized entry flagged `"synthesized": true`, with
a warning.

`counts.json` — `{pinned_commit, modules, declarations,
declarations_by_kind, proved, stubs, axioms, sorries}`. The pinned commit
is required (here or via `--pinned`): source URLs must point at an exact
commit, never at a moving branch. The numeric fields are cross-checked
against the records and reported in `coverage.json` under
`counts_cross_check`; a mismatch is a warning, not a silent correction —
the records are what the entries are built from, and a disagreement means
one of the two extractions is wrong and should be looked at.

Declaration and module records may also carry `aliases[]`, `authors[]`,
`citations[]`, `provenance_label`, `provenance_note` and (declarations)
`blueprint_refs[]` (schema under "Provenance and citations" below); when
present they are validated with the same strictness as prose-supplied
values, and a bad provenance label or citation shape is fatal. Two
extraction-lane shapes are normalised on ingest, carrying over only what
the record literally contains: display-form provenance labels
("unclassified — audit pending", "definition/construction") map to the
enum, and `{type, text}` references (`arxiv` / `doi` / `url` /
`author_year`, e.g. `"Tate (1950)"`) become citations with title `null`
— never invented — and relation `primary-source`, meaning "reference
cited in the source record, relation not yet audited"; a prose record
may reclassify. An extraction `unclassified` label does not override the
more specific mechanical status label (`stub` / `conjecture-open` /
`definition-construction`). Extraction `explanation` is deliberately not
taken as encyclopedia prose: it duplicates the docstring, and prose
states must mean what they say.

Minor key aliases (`full_name`, `doc`, `deps`, `commit`, …) are accepted so
small schema drift in the extraction lane does not break the build, but
unknown `status` values are fatal: status is load-bearing for canon, so it
is never guessed.

## Output

### `data/entries.json` — one record per declaration

| field | meaning |
|---|---|
| `id` | stable identifier, equal to `slug` |
| `slug` | stable URL-safe identifier (scheme below) |
| `url` | `article.html?slug=<slug>` |
| `name` | fully qualified name, verbatim |
| `namespace` | name minus its last component (`""` if none) |
| `aliases` | alternative names / search phrases, `[]` until supplied |
| `authors` | authors of the entry/result as recorded, `[]` until supplied; never guessed |
| `citations` | `[{authors, year, title, arxiv, doi, url, relation, note}]`, `[]` until supplied |
| `provenance_label` | one of the provenance enum below |
| `provenance_note` | basis for the label, stated positively from module, topic, and status |
| `search_text` | name, namespace, title, slug, aliases, statement, docstring, explanation, why_it_matters, module, topic, authors, provenance label and note, kind, status, and citation authors/year/title/arXiv/DOI/relation, whitespace-collapsed (case preserved; the site case-folds) |
| `title` | plain-language title from the last name component |
| `kind`, `status` | as extracted (`status` normalised to the four values) |
| `module`, `module_slug` | containing module and its slug |
| `topic` | top-level directory under `GppVerify/`, or `root` for top-level files |
| `file`, `line` | source location, `file` relative to `GppVerify/` |
| `statement`, `docstring` | verbatim; `docstring` is `null` when absent |
| `entry_state` | `generated` / `draft` / `prose-complete` / `audited` (gate below) |
| `audited_by`, `audit_date` | audit marker from the prose record, else `null` |
| `blueprint_refs` | `[{file, line, label, lean_name}]` as extracted, else `[]` |
| `figures` | figure records (schema under "Figures" below), `[]` until supplied |
| `explanation`, `why_it_matters` | prose, or `null` until a prose batch supplies it |
| `dependencies` | `[{name, slug, resolved}]`; `resolved: false` means the dependency is outside the extracted set (e.g. Mathlib) and has no entry here |
| `dependents` | `[{name, slug}]`, computed as the reverse edges within the extracted set |
| `source_url` | `https://github.com/GoldenPhysicsProject/GPPVerify/blob/<pinned>/GppVerify/<file>#L<line>` |

### `data/module-entries.json` — one record per module

`id` (= `slug`), `slug`, `url` (`module.html?slug=<slug>`), `module`,
`namespace`, `title`, `aliases`, `authors`, `citations`,
`provenance_label`, `provenance_note`, `search_text` (same construction;
no statement/docstring/status), `topic`, `file`,
`imports` (`[{module, slug, resolved}]`), `declaration_slugs` (in source
order), `declaration_count`, `proved_count`, `stub_count`, `open_count`,
`definition_count` (all computed from the declaration records and
cross-checked against `modules.json`), `entry_state`, `explanation`,
`why_it_matters`, `figures`, `synthesized`, `source_url`.

### `data/coverage.json`

`pinned_commit`, `source_repo`, `totals` and `per_topic` — each with
`declarations`, `modules`, `proved`, `stubs`, `open`, `definitions`,
`by_kind`, `entry_states`, `module_entry_states`, `provenance_labels`
(declaration counts for **every** label in the enum, zeros included, so
absence of `gpp-native-novel` is visible rather than implied),
`module_provenance_labels`, `citation_coverage`
(`{entries_with_citations, entries_total, citations_total,
fraction_with_citations}` — declarations with ≥1 citation) and
`module_citation_coverage`, and `figure_coverage`
(`{entries_with_figures, figures_total, modules_with_figures,
module_figures_total}`) — plus `unresolved_dependencies`,
`counts_cross_check`, and `warnings`. This is the file the site reads for
every count it displays.

Declaration slugs and module slugs are separate namespaces. The generator
asserts that the final slugs are unique within each namespace. The stable
identifier of a declaration entry is its slug, and the entry is addressed
as **`article.html?slug=<slug>`**. A module entry is addressed as
`module.html?slug=<slug>`.

## Slug scheme

The generator first computes a readable base slug from the fully qualified
name. It splits the name on `.` and spells out Greek letters, subscript
digits, and primes in each component, so `Δ` becomes `delta`, `φ` becomes
`phi`, `₁` becomes `1`, and `'` becomes `prime`. It then splits each
component into words at camelCase and snake_case boundaries, and it also
splits acronym boundaries, so `shadowInvolution_fixed_line` becomes the
words `shadow involution fixed line` and `SDelta` becomes the words
`s delta`. It lowercases the words, strips accents, and joins all of the
words with `-`.

Examples:

- `GppVerify.Shadow.fixedLine_iff` → `gpp-verify-shadow-fixed-line-iff`
- `GppVerify.Fock.vacuum_Δ_eigenvalue` → `gpp-verify-fock-vacuum-delta-eigenvalue`
- `GppVerify.rootParity'` → `gpp-verify-root-parity-prime`

The base slug folds case distinctions and underscore and camelCase
distinctions, so two different names in the same namespace can produce the
same base slug. For example, `fixedLine_iff` and `fixed_line_iff` in the
same namespace both produce a base slug ending in `fixed-line-iff`. The
generator resolves every such collision with a deterministic suffix. Only
a name whose base slug collides with the base slug of another name in the
same namespace receives a suffix, and the suffix consists of two hyphens
followed by the first six hexadecimal characters of the SHA-256 hash of
the full declaration name or the full module name. Every non-colliding
name keeps its readable base slug unchanged. The same rule applies to
declaration slugs and to module slugs, and each namespace is resolved
separately. The final slug is therefore a pure function of the full name
and of the collision set in its namespace, and it is stable across runs
and across machines for a fixed set of names. The generator asserts that
the final slugs are unique within each namespace after suffixing. A
collision that remained after suffixing would be fatal, and the generator
would write nothing rather than merge two entries under one URL.
Duplicate declaration names in the input are also fatal. One consequence
of this rule is accepted and recorded here. If a collision partner is
later removed from the extracted set, the surviving name no longer
collides, its suffix drops, and its slug returns to the readable base
slug. The URL of that entry therefore changes when its collision partner
is removed.

A generated title uses the same word splitting on the last component of
the name only. The generator keeps acronyms such as `RH` and `CFT`
capitalised, and it also keeps a small proper-name list that includes
`Riemann`, `Haar`, and `Fock` capitalised. A generated title restates the
name and nothing more. It does not summarise the statement, and it does
not add a claim that the statement does not make.

## Entry states and the prose merge

Every entry starts in the **`generated`** state. A generated entry
contains the machine record only, which consists of the statement, the
docstring, the status, and the links. It contains no prose written for
the encyclopedia, and the site labels it as generated.

Prose batches upgrade entries by writing prose files, never by editing
`data/*.json` (generated output is regenerated wholesale; hand edits would
be lost and would desync the counts). Prose lives in
`entries/prose/<topic>.json`, one file per topic, mapping slug → prose
record:

```json
{
  "gpp-verify-shadow-fixed-line-iff": {
    "explanation": "What the statement says, in plain language.",
    "why_it_matters": "What it is used for, claiming no more than is proved.",
    "entry_state": "prose-complete",
    "aliases": ["critical line fixed as a set"],
    "authors": ["…as recorded…"],
    "citations": [{
      "authors": ["…"], "year": 2026, "title": "…",
      "arxiv": null, "doi": null, "url": null,
      "relation": "gpp-paper",
      "note": "How this source relates to the entry, and what remains unknown."
    }],
    "provenance_label": "gpp-formalization-known",
    "provenance_note": "Why this label, and what record supports it.",
    "audited_by": "Who checked this prose against the statement",
    "audit_date": "2026-12-18"
  }
}
```

A prose record may set any subset of `explanation`, `why_it_matters`,
`entry_state`, `aliases`, `authors`, `citations`, `figures`, `provenance_label`,
`provenance_note`, `audited_by`, `audit_date` (plus `applies_to`). Only
fields actually present are merged, replacing the generated defaults: a
**metadata-only** record (citations/aliases/provenance, no prose)
upgrades no entry state.

The states, in order, and the exact gate between them — prose is honest
about whether anyone has checked it:

- An entry in the **`generated`** state contains the machine record only
  and contains no encyclopedia prose.
- An entry in the **`draft`** state has an `explanation` and a
  `why_it_matters` field, and that prose has not been audited against the
  statement. The generator infers this state when both prose fields are
  present and no state is claimed, because written prose is a draft until
  it has been checked. The site labels drafts as unaudited.
- An entry in the **`prose-complete`** state has prose that was written
  and then audited against the statement. The generator accepts this
  state only when the record carries an audit marker that names who
  checked the prose in `audited_by` and gives the date of the check in
  `audit_date` as a real `YYYY-MM-DD` date. A `prose-complete` record
  without the audit marker is fatal, and the record must instead supply
  the marker, use the `audited` state, or use the `draft` state.
  Unaudited prose therefore cannot be presented as complete.
- An entry in the **`audited`** state carries the explicit claim that a
  second pass checked the prose against the statement and against the
  source. The audit checks that the hypotheses are named, that the status
  is stated exactly, and that the prose makes no claim beyond the
  statement. The prose for a stub states that the proof is not supplied,
  and the prose for an open proposition states what remains to be
  derived. The record should also carry `audited_by` and `audit_date` so
  that the audit is attributable and dated.

All encyclopedia prose is written in complete sentences. It contains no
filler words, no shortened sentences, and no sentence fragments. The
prose is plain and exact, and every sentence states a fact that the
statement, the source, or a cited record supports. A title restates the
name. An explanation states what the statement says. The `why_it_matters`
field states what the result or construction is used for, and it claims
no more than the statement proves. The generator does not write
explanation prose, and it leaves `explanation` and `why_it_matters` as
`null` until a prose record supplies them. The descriptive text that the
generator does write, which consists of the provenance notes and the
coverage warnings, is also written in complete sentences. An entry with
little that can be stated exactly keeps its `generated` or `draft` label
rather than receiving generic prose.

Module prose uses the same files with `"applies_to": "module"` and the
module slug as key; declaration prose is the default.

Merge step, as implemented in `generate_entries.py`: at generation time the
generator loads every `prose/*.json`, applies each record to the entry with
that slug, and sets `entry_state` from the prose record. Prose is therefore
the source of truth for entry state, and `coverage.json` entry-state counts
are computed from the merged result. The merge fails with an error and writes nothing in each of the following cases:

- a prose slug with no matching entry (the declaration was renamed or
  removed — the prose must be rekeyed or retired deliberately, never
  silently dropped);
- the same slug (for the same `applies_to`) defined in two prose files;
- an unknown field (a misspelled `provenance_label` must not be silently
  dropped), an unknown `entry_state`, or `draft`/`prose-complete`/
  `audited` without both prose fields;
- `prose-complete` without its audit marker (`audited_by` + `audit_date`),
  or a malformed `audit_date`;
- a `provenance_label` outside the enum below, or a malformed citation
  (unknown field, relation outside its enum, non-integer year, URL not
  http(s), or a citation identifying nothing — at least one of
  title/arXiv/DOI/URL, or authors with a year, is required).

Workflow for a prose batch: pick a topic, write or extend
`prose/<topic>.json` for a batch of slugs (slugs are listed in
`data/entries.json`) as `draft`, regenerate, and check the entry-state
counts in `coverage.json` moved by exactly the batch size. Audit is a
separate pass: check each draft against its statement, then flip it to
`prose-complete` with `audited_by`/`audit_date` (or to `audited`). The
audit pass does not rewrite prose in the same step, so the audit trail is
visible in version control.

## Provenance and citations

`provenance_label` is one of a fixed enum. What each label asserts:

| label | meaning |
|---|---|
| `gpp-native-novel` | result/construction originating in GPP, novel as far as the cited record shows |
| `gpp-formalization-known` | known mathematics, formalized in GPPVerify |
| `external-imported` | imported from an external library/source (e.g. Mathlib) |
| `classical-transcribed` | classical result transcribed into the corpus |
| `definition-construction` | a definition or construction, not a claim of a theorem |
| `falsifier-nogo` | a falsifier / no-go / counterexample entry |
| `conjecture-open` | open proposition / conjecture packaging |
| `stub` | statement present, proof not supplied |
| `numerical-evidence` | numerical evidence, not a proof |
| `unclassified-audit-pending` | provenance unknown; not yet audited |

Defaults are conservative and mechanical. The generator maps extraction
status `stub` → `stub`, `open` → `conjecture-open`, `definition` →
`definition-construction` (note says the label is mechanical and origin
beyond the status is unknown), and **everything else — every proved
declaration and every module — to `unclassified-audit-pending`**, its
note stating the entry's module, topic, and status positively. It never auto-claims
`gpp-native-novel`, and proved-ness alone says nothing about origin: a
proved entry may be novel, classical, or imported, and only an audit
against the record (papers, blueprint, prior literature) can say which.
Prose/extraction records may set a stronger label; whoever sets
`gpp-native-novel` must be able to point at the supporting record, stated
in `provenance_note` and backed by `citations` where a paper or source
exists. When in doubt, leave it unclassified — the classification stands in
the coverage record; a wrong novelty claim is a canon violation.

`citations[]` entries are `{authors[], year, title, arxiv, doi, url,
relation, note}` with `relation` one of `primary-source` (the work the result
comes from), `formalized-from` (the text formalized), `imported` (the
library/source imported from), `blueprint` (the GPP blueprint), or
`gpp-paper` (a GPP paper). The optional `note` field preserves the recorded relation text and any unknown-field information from the source record, so normalization to the relation enum drops nothing. Optional fields are `null` when unknown —
never fill a year, arXiv id, DOI or URL from memory or plausibility:
**never invent a citation.** An entry with no citation yet carries
`citations: []`, and `coverage.json` reports exactly how many entries
that is, overall and per topic.

## Fixture

`fixture/` holds a small hand-written input set (12 declarations, 5
modules, 4 topics) in the extraction schema, including a stub, an open
proposition, a structure, an instance, unicode and prime characters in
names, a root-topic file, and one unresolved external dependency, plus
prose records demonstrating aliases/authors/citations/provenance and the
entry-state gate (one `draft`, one `prose-complete` with audit marker,
one `audited`, and one metadata-only module record that stays
`generated`). Fixture citations are explicitly labelled "not a real
reference" — they demonstrate shape, assert nothing. Its pinned commit is
the obviously fake `fixture000…`, so fixture output can never be mistaken
for real data. Run and verify:

```sh
python3 generate_entries.py fixture --out-dir fixture/out --prose-dir fixture/prose
python3 -m unittest test_generate_entries -v
```

The tests cover the search and provenance fields on every entry and the
conservative provenance defaults, under which the generator never assigns
`gpp-native-novel` automatically and a proved entry without prose carries
the unknown provenance label. The tests also cover fixture citation
coverage overall and per topic, the metadata-only merge, and the draft
and audit gate, under which unaudited prose infers the `draft` state and
a `prose-complete` record without an audit marker is fatal. The tests
cover the normalisation of extraction display labels and of `{type, text}`
citations. The tests cover slug collisions in both namespaces and assert
that only the colliding names receive the deterministic suffix, that every
non-colliding slug is unchanged, that the final slugs are unique, and
that the suffix drops when the collision partner is removed. The negative
tests assert that a bad `provenance_label` and malformed citations are
fatal and that a failed run writes nothing.

`fixture/out/` is the verified output of that run, kept as evidence. Real
output goes to `data/` and is produced only from real extraction data —
never copy fixture output there.

## Limitations

- The `dependents` field and the resolved entries in the `dependencies`
  field cover only the extracted set. A dependency on Mathlib or on
  another library is flagged with `resolved: false` and carries a
  computed base slug, and it has no entry in this encyclopedia.
- A generated title is a heuristic restatement of the name, so `eCorr`
  becomes "E corr". A prose batch supplies the exact title for an entry
  when it writes the prose for that entry. Until that batch is written,
  the statement is the content of the entry.
- The topic of an entry is its top-level directory only. The generator
  does not invent a finer grouping, because finer grouping belongs to the
  site and to the prose records.
- Provenance beyond the mechanical status mapping is audit work, and
  authors, aliases, and citations are also audit and prose work. Until
  that work is done, an entry carries the
  `unclassified-audit-pending` label and empty lists, and `coverage.json`
  counts the gap exactly. The generator does not fill the gap by
  inference.

## Figures

Diagrams and visualizations belong in the encyclopedia where they are
appropriate and helpful, and tables and plots belong where they are
excellent. A figure is generated from the work itself where possible, is
accurately labelled with its axes, units, source, and pinned commit,
carries alt text, and asserts no more than the statement or data it
illustrates supports. There is no decorative stock imagery. Every caption
is written in complete sentences, with no filler and no fragments.

Entry records, module records, and concept records may each carry a
`figures` list. The generator passes `figures` through from extraction
records and from prose merge records (a figures-only prose record is
metadata and upgrades no entry state), validates every record, and
defaults the field to `[]`. Figure titles, captions, alt text, data
basis, and labels are included in `search_text`, and `coverage.json`
counts figures under `figure_coverage`. Each figure record is:

```json
{
  "id": "disk-coordinate",
  "kind": "diagram",
  "title": "The disk coordinate and the shadow inversion",
  "caption": "Complete sentences stating what the figure shows and what it does not claim.",
  "alt_text": "A description of the figure for a reader who cannot see it.",
  "src": "assets/figures/disk-coordinate.svg",
  "source": "figures/make_figures.py",
  "pinned_commit": "29eb87b7d2e2f1931d46c6b279c9b4328ed4726e",
  "data_basis": "What the figure was generated from, stated exactly.",
  "label": "exact coordinate diagram"
}
```

The fields `id`, `kind`, `title`, `caption`, `alt_text`, `src`, `source`,
`pinned_commit`, and `data_basis` are required and must be non-empty.
The `kind` is one of `diagram`, `plot`, `table`, or `dependency-graph`.
The `id` is a lowercase slug and is unique within the entry. The
`caption` must be complete sentences ending in terminal punctuation.
The `src` is a relative asset path or inline SVG markup; absolute paths,
URLs, and `..` segments are fatal, as are unknown fields, an unknown
`kind`, and a duplicate `id`. Two fields are optional. The `label` states
the figure's epistemic standing in plain words — for example "exact
coordinate diagram", "exact data plot", "illustrative schematic", or
"numerical evidence table" — and is shown with the figure so that an
illustrative schematic is never read as a proved statement. A figure of
kind `table` may carry `table: {columns, rows}`, where every row holds
exactly as many non-empty strings as there are columns, so that the site
and the app can render the table as text rather than only as an image.

Static figures remain labelled exact or illustrative, as the label and
caption state. Interactive simulations are a separate lane and are not
figure records: where a mechanism is genuinely explorable, a simulation
computes the actual mathematics for the reader to explore, and a
simulation is never presented as a proof. The `kind` value `simulation`
is therefore rejected here, so that the two lanes cannot be confused in
the data.

The first figures are generated by `../figures/make_figures.py` into
`../figures/assets/` with a manifest at `../figures/figures.json`, and
copied into the site at `site/assets/figures/`. The manifest records are
in exactly this schema and are attached to concept, entry, and module
records by copying the record into that record's `figures` list.

## Prose batches merged (2026-12-18)

The three prose batches under `../prose/` were converted into
`prose/<topic>.json` by `convert_prose_batches.py`, which matches every
record by declaration name against the extraction, computes slugs with
the generator logic, normalizes free-text provenance labels to the
enum, and structures citations without inventing bibliographic fields.
Unknown citation placeholders are recorded as gaps in the provenance
note rather than counted as citations. Batches 1 and 2 carry the audit
marker of the GPPWiki audit lane, and batch 3 carries a batch
self-audit marker, which names that weaker check exactly. After the
merge the entry states are 18,177 generated, 37 draft, 174
prose-complete, and 0 audited, and citation coverage is 193 of 18,388
declarations with 226 citations in total.
