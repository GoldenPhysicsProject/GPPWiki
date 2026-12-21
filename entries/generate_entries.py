#!/usr/bin/env python3
"""Generate GPPWiki entry records for every GPPVerify declaration and module.

Reads the extraction lane's JSON (declarations.json, modules.json, counts.json)
and writes, deterministically:

    <out-dir>/entries.json         one record per declaration
    <out-dir>/module-entries.json  one record per module
    <out-dir>/coverage.json        totals + per-topic counts + cross-checks

Canon: an entry asserts no more than its statement proves. Generated records
carry the statement, docstring and status exactly as extracted; prose is
merged in from separate prose files (see README.md) and entry_state records
how far that prose has got: generated / draft / prose-complete / audited.
Draft is written-but-unaudited prose; prose-complete is accepted only with
an audit marker (audited_by + audit_date), audited only as an explicit
state — see README. Counts in
coverage.json are computed from the records, never hand-typed, and are
cross-checked against counts.json when it is present.

Every entry is searchable and carries provenance: aliases, authors,
citations, a provenance_label from a fixed enum, a provenance_note, and a
search_text concatenating name, namespace, aliases, statement, docstring,
explanation, module, topic, authors and provenance label (plus title,
why_it_matters and citation text). Defaults are conservative: the generator
never auto-claims gpp-native-novel. Stub / open / definition statuses map
mechanically to stub / conjecture-open / definition-construction; every
other entry is unclassified-audit-pending, its note stating its place
in GPPVerify positively, until a prose merge file supplies a label
(and citations) that the record supports. Citations are never invented:
they come only from extraction records or prose files, shape-validated.

Base-slug collisions are resolved deterministically: only the colliding
names get a --<first 6 hex of sha256(full name)> suffix (see assign_slugs);
non-colliding slugs are unchanged. Duplicate declaration names, and any
residual slug collision after suffixing, are fatal: the run reports the error
and writes nothing, rather than silently merging two entries.
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath

SCRIPT_DIR = Path(__file__).resolve().parent
REPO = "GoldenPhysicsProject/GPPVerify"

# draft sits between generated and prose-complete: prose is written but
# has not passed an audit against the statement. prose-complete requires
# an audit marker (audited_by + audit_date); see load_prose.
ENTRY_STATES = ("generated", "draft", "prose-complete", "audited")
STATUSES = ("proved", "stub", "open", "definition")

# Provenance labels (fixed enum; anything else in extraction or prose data
# is fatal, so a typo can never silently become a novelty claim).
PROVENANCE_LABELS = (
    "gpp-native-novel",
    "gpp-formalization-known",
    "external-imported",
    "classical-transcribed",
    "definition-construction",
    "falsifier-nogo",
    "conjecture-open",
    "stub",
    "numerical-evidence",
    "unclassified-audit-pending",
)
CITATION_RELATIONS = (
    "primary-source",
    "formalized-from",
    "imported",
    "blueprint",
    "gpp-paper",
)
CITATION_FIELDS = ("authors", "year", "title", "arxiv", "doi", "url", "relation", "note")
# Figure records (see README, "Figures"). A figure asserts no more than its
# statement or data supports: kind and label say whether it is an exact
# diagram, an exact data plot/graph, an illustrative schematic, or a
# numerical-evidence table. Interactive simulations are a separate lane and
# are not figure records: a simulation computes the actual mathematics for
# exploration and is never presented as a proof.
FIGURE_KINDS = ("diagram", "plot", "table", "dependency-graph")
FIGURE_FIELDS = (
    "id", "kind", "title", "caption", "alt_text", "src", "source",
    "pinned_commit", "data_basis", "label", "table",
)
FIGURE_REQUIRED = (
    "id", "kind", "title", "caption", "alt_text", "src", "source",
    "pinned_commit", "data_basis",
)
# Mechanical status -> provenance mapping. Deliberately absent: "proved".
# A proved entry's origin (novel, known, imported, ...) is an audit
# judgement, never a mechanical inference, so proved entries default to
# unclassified-audit-pending. gpp-native-novel is never assigned here.
STATUS_PROVENANCE = {
    "stub": "stub",
    "open": "conjecture-open",
    "definition": "definition-construction",
}
# Fields a prose merge record may set. Unknown keys are fatal (a misspelled
# provenance_label must not be silently dropped).
PROSE_FIELDS = (
    "explanation", "why_it_matters", "entry_state", "applies_to",
    "aliases", "authors", "citations", "figures",
    "provenance_label", "provenance_note",
    "audited_by", "audit_date",
)
STATUS_ALIASES = {
    "proved": "proved",
    "proven": "proved",
    "complete": "proved",
    "stub": "stub",
    "sorry": "stub",
    "open": "open",
    "conjecture": "open",
    "proposition": "open",
    "definition": "definition",
    "def": "definition",
    "defined": "definition",
}

# Greek letters and common Lean unicode, spelled out so slugs stay readable
# (Delta and delta both become "delta": a genuine base-slug collision if both
# occur in otherwise identical names; assign_slugs suffixes those names).
UNICODE_WORDS = {
    "α": "alpha", "β": "beta", "γ": "gamma", "δ": "delta", "ε": "epsilon",
    "ζ": "zeta", "η": "eta", "θ": "theta", "ι": "iota", "κ": "kappa",
    "λ": "lambda", "μ": "mu", "ν": "nu", "ξ": "xi", "π": "pi", "ρ": "rho",
    "σ": "sigma", "τ": "tau", "υ": "upsilon", "φ": "phi", "χ": "chi",
    "ψ": "psi", "ω": "omega",
    "Α": "alpha", "Β": "beta", "Γ": "gamma", "Δ": "delta", "Ε": "epsilon",
    "Ζ": "zeta", "Η": "eta", "Θ": "theta", "Ι": "iota", "Κ": "kappa",
    "Λ": "lambda", "Μ": "mu", "Ν": "nu", "Ξ": "xi", "Π": "pi", "Ρ": "rho",
    "Σ": "sigma", "Τ": "tau", "Υ": "upsilon", "Φ": "phi", "Χ": "chi",
    "Ψ": "psi", "Ω": "omega",
    "₀": "0", "₁": "1", "₂": "2", "₃": "3", "₄": "4",
    "₅": "5", "₆": "6", "₇": "7", "₈": "8", "₉": "9",
    "′": " prime ", "'": " prime ",
}

# Words kept capitalised in plain-language titles.
PROPER_WORDS = {
    "riemann", "haar", "fock", "virasoro", "tate", "weil", "euler",
    "dirichlet", "mellin", "fourier", "laplace", "hilbert", "banach",
    "schur", "kronecker", "abel", "cesaro", "toeplitz", "krein",
    "mathlib", "lean", "gpp", "gppverify",
}


class EntryError(Exception):
    """Fatal validation failure: report and exit nonzero, write nothing."""


# --------------------------------------------------------------------------
# Slugs and titles
# --------------------------------------------------------------------------

def _expand_unicode(text: str) -> str:
    return "".join(UNICODE_WORDS.get(ch, ch) for ch in text)


def _split_words(component: str) -> list[str]:
    """Split one dotted-name component into words (camelCase, snake_case)."""
    text = _expand_unicode(component)
    text = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", text)
    text = re.sub(r"(?<=[A-Z])(?=[A-Z][a-z])", " ", text)
    text = unicodedata.normalize("NFKD", text)
    text = text.encode("ascii", "ignore").decode("ascii")
    return [w for w in re.split(r"[^A-Za-z0-9]+", text) if w]


def slugify(name: str) -> str:
    """Stable, URL-safe slug for a fully qualified Lean name or module name.

    Each dotted component is split into words (camelCase and snake_case
    boundaries, Greek letters spelled out, primes become "prime"), lowercased,
    and joined with hyphens across the whole name:

        GppVerify.Shadow.shadowInvolution_fixed_line
            -> gpp-verify-shadow-shadow-involution-fixed-line

    This is the *base* slug: a pure function of the name, stable across
    runs and machines. It is not injective (case and underscore/camelCase
    distinctions are folded), so the final slug comes from assign_slugs(),
    which suffixes only the names whose base slugs collide.
    """
    words: list[str] = []
    for component in name.split("."):
        words.extend(w.lower() for w in _split_words(component))
    slug = "-".join(words)
    if not slug:  # e.g. a name made only of symbols
        slug = "decl-" + hashlib.sha1(name.encode("utf-8")).hexdigest()[:10]
    return slug


def assign_slugs(names: list[str]) -> dict[str, str]:
    """Final slugs for a set of names (one namespace: declarations or modules).

    Coordinator rule: keep the readable base slug; ONLY names whose base
    slug collides with another name in the set get a deterministic suffix
    ``--<first 6 hex of sha256(full name)>``; non-colliding slugs are
    unchanged. The result is a pure function of the names and their
    collision set, so it is stable across runs and machines. Accepted
    consequence, recorded in README: if a collision partner is later
    removed, the survivor's suffix drops and its slug returns to the base
    form (its URL changes). Uniqueness of the final slugs is asserted
    here; a residual collision (e.g. a suffixed slug meeting another
    name's base slug, or a 6-hex prefix clash inside a group) is fatal
    rather than silently merging two entries under one URL.
    """
    by_base: dict[str, list[str]] = defaultdict(list)
    for name in names:
        by_base[slugify(name)].append(name)
    assigned: dict[str, str] = {}
    for base, group in by_base.items():
        if len(group) == 1:
            assigned[group[0]] = base
        else:
            for name in group:
                suffix = hashlib.sha256(name.encode("utf-8")).hexdigest()[:6]
                assigned[name] = f"{base}--{suffix}"
    by_slug: dict[str, list[str]] = defaultdict(list)
    for name, slug in assigned.items():
        by_slug[slug].append(name)
    residual = {slug: ns for slug, ns in by_slug.items() if len(ns) > 1}
    if residual:
        lines = ["slug collisions remain after deterministic suffixing:"]
        for slug, ns in sorted(residual.items()):
            lines.append(f"  {slug}: {', '.join(sorted(ns))}")
        lines.append(
            "Refusing to merge distinct entries under one slug. "
            "Rename a declaration/module or extend the slug scheme deliberately."
        )
        raise EntryError("\n".join(lines))
    return assigned


def _collision_warning(kind: str, names: list[str],
                       assigned: dict[str, str]) -> str | None:
    """One summary warning when base-slug collisions were suffixed."""
    suffixed = [n for n in names if assigned[n] != slugify(n)]
    if not suffixed:
        return None
    groups = len({slugify(n) for n in suffixed})
    group_word = "group" if groups == 1 else "groups"
    kind_word = kind if len(suffixed) == 1 else kind + "s"
    return (
        f"There are {groups} {kind} base-slug collision {group_word} "
        f"affecting {len(suffixed)} {kind_word}. Each colliding slug "
        "carries a suffix consisting of two hyphens followed by the first "
        "six hexadecimal characters of the SHA-256 hash of the full name. "
        "Every non-colliding slug is unchanged."
    )


def plain_title(name: str) -> str:
    """Plain-language title from the last component of a declaration name.

    Heuristic only: it restates the name in words, it does not summarise the
    statement. Prose batches may replace it later; until then the statement
    itself is the content of the entry.
    """
    last = name.rsplit(".", 1)[-1]
    words = _split_words(last)
    if not words:
        return name
    titled = []
    for i, word in enumerate(words):
        if len(word) >= 2 and word.isupper():
            titled.append(word)  # acronym: RH, CFT, ...
        elif word.lower() in PROPER_WORDS:
            titled.append(word.capitalize())
        elif i == 0:
            titled.append(word.capitalize())
        else:
            titled.append(word.lower())
    return " ".join(titled)


# --------------------------------------------------------------------------
# Input loading (tolerant of wrapper shapes and minor key aliases)
# --------------------------------------------------------------------------

def _first(record: dict, keys: tuple[str, ...], default=None):
    for key in keys:
        if key in record and record[key] is not None:
            return record[key]
    return default


def _load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise EntryError(f"missing input file: {path}")
    except json.JSONDecodeError as exc:
        raise EntryError(f"invalid JSON in {path}: {exc}")


def _as_records(data, wrapper_keys: tuple[str, ...], path: Path) -> list[dict]:
    if isinstance(data, list):
        records = data
    elif isinstance(data, dict):
        records = None
        for key in wrapper_keys:
            if isinstance(data.get(key), list):
                records = data[key]
                break
        if records is None:
            # Mapping of name -> record.
            records = []
            for name, rec in data.items():
                if isinstance(rec, dict):
                    rec = dict(rec)
                    rec.setdefault("name", name)
                    records.append(rec)
    else:
        raise EntryError(f"{path}: expected a JSON list or object")
    for rec in records:
        if not isinstance(rec, dict):
            raise EntryError(f"{path}: every record must be a JSON object")
    return records


def _name_list(value) -> list[str]:
    """Normalise a list of names that may be strings or {name/module} dicts."""
    if value is None:
        return []
    if isinstance(value, str):
        return [value]
    names = []
    for item in value:
        if isinstance(item, str):
            names.append(item)
        elif isinstance(item, dict):
            name = _first(item, ("name", "module", "full_name"))
            if name:
                names.append(str(name))
    return names


# --------------------------------------------------------------------------
# Aliases / authors / citations / provenance validation
# --------------------------------------------------------------------------

def _string_list(value, context: str) -> list[str]:
    """Normalise aliases/authors: a string or list of non-empty strings."""
    if value is None:
        return []
    if isinstance(value, str):
        value = [value]
    if not isinstance(value, list):
        raise EntryError(f"{context}: expected a list of strings, got {value!r}")
    out: list[str] = []
    for item in value:
        if not isinstance(item, str) or not item.strip():
            raise EntryError(
                f"{context}: every entry must be a non-empty string, got {item!r}"
            )
        item = item.strip()
        if item not in out:
            out.append(item)
    return out


def _convert_extraction_citation(cit: dict, where: str) -> dict:
    """Convert an extraction-lane {type, text} reference to citation shape.

    Only what the text literally contains is carried over: an arXiv id, a
    DOI, a URL, or author–year parsed from "Name (YYYY)". Title stays
    null — never invented. Relation defaults to primary-source, meaning
    "reference cited in the source record, relation not yet audited";
    a prose record may reclassify it. Unknown types are fatal.
    """
    ctype, text = cit.get("type"), cit.get("text")
    if not isinstance(text, str) or not text.strip():
        raise EntryError(f"{where}: extraction citation text must be non-empty")
    text = text.strip()
    base = {"authors": [], "year": None, "title": None, "arxiv": None,
            "doi": None, "url": None, "relation": "primary-source",
            "note": None}
    if ctype == "arxiv":
        base["arxiv"] = re.sub(r"^arxiv:\s*", "", text, flags=re.IGNORECASE)
    elif ctype == "doi":
        base["doi"] = re.sub(r"^doi:\s*", "", text, flags=re.IGNORECASE)
    elif ctype == "url":
        base["url"] = text
    elif ctype == "author_year":
        match = re.match(r"^(.+?)\s*\((\d{4})\)$", text)
        if match:
            base["authors"] = [match.group(1).strip()]
            base["year"] = int(match.group(2))
        else:
            base["title"] = text
    else:
        raise EntryError(
            f"{where}: unknown extraction citation type {ctype!r}; "
            "expected arxiv/doi/url/author_year or the full citation shape"
        )
    return base


def _validate_citations(value, context: str) -> list[dict]:
    """Validate and normalise citations; shape errors are fatal.

    Each citation is {authors[], year, title, arxiv, doi, url, relation,
    note} with relation in CITATION_RELATIONS and at least one of
    title/arxiv/doi/url identifying the work. Missing optional fields are
    normalised to null (authors to []). The generator never invents a
    citation: this only checks records supplied by extraction or prose.
    """
    if value is None:
        return []
    if not isinstance(value, list):
        raise EntryError(f"{context}: citations must be a list, got {value!r}")
    citations = []
    for i, cit in enumerate(value):
        where = f"{context}: citations[{i}]"
        if not isinstance(cit, dict):
            raise EntryError(f"{where}: expected an object, got {cit!r}")
        if set(cit) == {"type", "text"}:
            cit = _convert_extraction_citation(cit, where)
        unknown = sorted(set(cit) - set(CITATION_FIELDS))
        if unknown:
            raise EntryError(
                f"{where}: unknown field(s) {unknown}; "
                f"expected subset of {list(CITATION_FIELDS)}"
            )
        relation = cit.get("relation")
        if relation not in CITATION_RELATIONS:
            raise EntryError(
                f"{where}: relation {relation!r}; "
                f"expected one of {list(CITATION_RELATIONS)}"
            )
        year = cit.get("year")
        if year is not None and (
            isinstance(year, bool) or not isinstance(year, int)
            or not 1 <= year <= 9999
        ):
            raise EntryError(f"{where}: year must be an integer or null, got {year!r}")
        normalised = {"authors": _string_list(cit.get("authors"), f"{where}.authors"),
                      "year": year}
        for field in ("title", "arxiv", "doi", "url"):
            field_value = cit.get(field)
            if field_value is not None:
                if not isinstance(field_value, str) or not field_value.strip():
                    raise EntryError(
                        f"{where}: {field} must be a non-empty string or null"
                    )
                field_value = field_value.strip()
                if field in ("arxiv", "doi") and any(c.isspace() for c in field_value):
                    raise EntryError(f"{where}: {field} must not contain whitespace")
                if field == "url" and not field_value.startswith(
                        ("http://", "https://")):
                    raise EntryError(f"{where}: url must start with http:// or https://")
            normalised[field] = field_value
        identified = (
            any(normalised[f] for f in ("title", "arxiv", "doi", "url"))
            or (normalised["authors"] and normalised["year"] is not None)
        )
        if not identified:
            raise EntryError(
                f"{where}: citation identifies nothing; at least one of "
                "title/arxiv/doi/url, or authors with a year, is required"
            )
        normalised["relation"] = relation
        note = cit.get("note")
        if note is not None and (not isinstance(note, str) or not note.strip()):
            raise EntryError(f"{where}: note must be a non-empty string or null")
        normalised["note"] = note.strip() if isinstance(note, str) else None
        citations.append(normalised)
    return citations


def _validate_provenance_label(value, context: str) -> str:
    """Validate against the enum, accepting display-form aliases.

    Extraction records may carry human display labels ("unclassified —
    audit pending", "definition/construction"); these normalise to the
    enum form. Anything that does not normalise to an enum member is
    fatal — normalisation never rescues an unknown label into a claim.
    """
    if isinstance(value, str):
        normalised = re.sub(r"[^a-z0-9]+", "-", value.strip().lower()).strip("-")
        if normalised in PROVENANCE_LABELS:
            return normalised
    raise EntryError(
        f"{context}: provenance_label {value!r}; "
        f"expected one of {list(PROVENANCE_LABELS)}"
    )


def _provenance_note(label: str, supplied_note, source: str,
                     status: str | None = None,
                     context: dict | None = None) -> str:
    """Provenance note, stated positively from what the record knows.

    Canon (Daniel, 2026-12-21): state what a thing is, at full strength
    and exact scope. A generated note therefore states the entry's place
    in GPPVerify — module, topic, kind, status — and its provenance
    label. It carries no not-claimed litany: the label itself, and the
    coverage record that counts every label, state the classification
    exactly, and novelty is claimed only where a prose record supplies
    the label with its supporting record.
    """
    if supplied_note is not None:
        if not isinstance(supplied_note, str) or not supplied_note.strip():
            raise EntryError(
                f"{source}: provenance_note must be a non-empty string or null"
            )
        return supplied_note.strip()
    ctx = context or {}
    module, topic, kind = ctx.get("module"), ctx.get("topic"), ctx.get("kind")
    place = "GPPVerify"
    if module:
        place += f", in module {module}"
    if topic:
        place += f" (topic {topic})"
    if label == "unclassified-audit-pending":
        if status:
            return (f"This {kind or 'entry'} is part of {place}, with "
                    f"status {status}. Its provenance classification "
                    f"stands in the encyclopedia coverage record.")
        return (f"This module is part of {place}. Its provenance "
                f"classification stands in the encyclopedia coverage "
                f"record.")
    if status is not None and STATUS_PROVENANCE.get(status) == label:
        if status == "stub":
            return (f"This entry is a stub in {place}: the statement is "
                    f"present and the proof is pending.")
        if status == "open":
            return (f"This entry is a named open obligation in {place}, "
                    f"recorded as a conjecture-open item.")
        if status == "definition":
            return (f"This entry is a definition or construction in "
                    f"{place}.")
        return f"This entry stands in {place} with status {status}."
    return (f"The provenance of this entry is {label}, recorded in "
            f"{source} together with its citations and prose record.")


def _default_provenance(status: str | None,
                        context: dict | None = None) -> tuple[str, str]:
    """Default (label, note) from status. Never gpp-native-novel."""
    label = STATUS_PROVENANCE.get(status or "", "unclassified-audit-pending")
    return label, _provenance_note(label, None, "the generator", status,
                                   context)


def _validate_blueprint_refs(value, context: str) -> list[dict]:
    """Blueprint cross-references as extracted: [{file, line, label,
    lean_name}]. Preserved verbatim (findability), never synthesised."""
    if value is None:
        return []
    if not isinstance(value, list):
        raise EntryError(f"{context}: blueprint_refs must be a list")
    refs = []
    for i, ref in enumerate(value):
        if not isinstance(ref, dict):
            raise EntryError(f"{context}: blueprint_refs[{i}] must be an object")
        refs.append({
            "file": ref.get("file"), "line": ref.get("line"),
            "label": ref.get("label"), "lean_name": ref.get("lean_name"),
        })
    return refs


def _validate_figures(value, context: str) -> list[dict]:
    """Validate and normalise figure records; shape errors are fatal.

    Each figure is {id, kind, title, caption, alt_text, src, source,
    pinned_commit, data_basis} with optional label (exact / illustrative /
    numerical wording shown with the figure) and, for kind "table", an
    optional table {columns, rows} of strings. The caption must be
    complete sentences ending in terminal punctuation, the alt text must
    describe the figure for a reader who cannot see it, and src is a
    relative asset path or inline SVG markup. A figure asserts no more
    than its statement or data supports, so data_basis and the pinned
    commit are required, never optional decoration.
    """
    if value is None:
        return []
    if not isinstance(value, list):
        raise EntryError(f"{context}: figures must be a list, got {value!r}")
    figures = []
    seen_ids = set()
    for i, fig in enumerate(value):
        where = f"{context}: figures[{i}]"
        if not isinstance(fig, dict):
            raise EntryError(f"{where}: expected an object, got {fig!r}")
        unknown = sorted(set(fig) - set(FIGURE_FIELDS))
        if unknown:
            raise EntryError(
                f"{where}: unknown field(s) {unknown}; "
                f"expected subset of {list(FIGURE_FIELDS)}"
            )
        missing = [f for f in FIGURE_REQUIRED
                   if not isinstance(fig.get(f), str) or not fig[f].strip()]
        if missing:
            raise EntryError(
                f"{where}: missing or empty required field(s) {missing}; "
                f"every figure carries {list(FIGURE_REQUIRED)}"
            )
        normalised = {f: fig[f].strip() for f in FIGURE_REQUIRED}
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", normalised["id"]):
            raise EntryError(
                f"{where}: id {normalised['id']!r} must be a lowercase "
                "slug of letters, digits, and hyphens"
            )
        if normalised["id"] in seen_ids:
            raise EntryError(f"{where}: duplicate figure id "
                             f"{normalised['id']!r} on one entry")
        seen_ids.add(normalised["id"])
        if normalised["kind"] not in FIGURE_KINDS:
            raise EntryError(
                f"{where}: kind {normalised['kind']!r}; "
                f"expected one of {list(FIGURE_KINDS)}"
            )
        if not normalised["caption"].endswith((".", "!", "?")):
            raise EntryError(
                f"{where}: caption must be complete sentences ending in "
                "terminal punctuation"
            )
        src = normalised["src"]
        if not src.startswith("<svg") and (
                src.startswith(("/", "http://", "https://", "data:"))
                or ".." in PurePosixPath(src).parts):
            raise EntryError(
                f"{where}: src must be a relative asset path or inline "
                f"SVG markup, got {src!r}"
            )
        label = fig.get("label")
        if label is not None:
            if not isinstance(label, str) or not label.strip():
                raise EntryError(f"{where}: label must be a non-empty "
                                 "string or null")
            normalised["label"] = label.strip()
        table = fig.get("table")
        if table is not None:
            if normalised["kind"] != "table":
                raise EntryError(f"{where}: table data is only valid for "
                                 "kind 'table'")
            if not isinstance(table, dict) or set(table) != {"columns", "rows"}:
                raise EntryError(f"{where}: table must be an object with "
                                 "exactly columns and rows")
            columns = _string_list(table["columns"], f"{where}.table.columns")
            rows = table["rows"]
            if not columns or not isinstance(rows, list) or not rows:
                raise EntryError(f"{where}: table needs columns and at "
                                 "least one row")
            norm_rows = []
            for row in rows:
                if (not isinstance(row, list) or len(row) != len(columns)
                        or not all(isinstance(c, str) and c.strip()
                                   for c in row)):
                    raise EntryError(
                        f"{where}: every table row must hold "
                        f"{len(columns)} non-empty strings"
                    )
                norm_rows.append([c.strip() for c in row])
            normalised["table"] = {"columns": columns, "rows": norm_rows}
        figures.append(normalised)
    return figures


def _namespace(name: str) -> str:
    return name.rsplit(".", 1)[0] if "." in name else ""


def _build_search_text(entry: dict) -> str:
    """Searchable text: name, namespace, aliases, statement, docstring,
    explanation, module, topic, authors, provenance label, plus title,
    slug, why_it_matters, provenance_note, kind/status and citation text.
    Whitespace is collapsed; case is preserved (the site case-folds)."""
    parts: list[str] = [
        entry.get("name") or entry.get("module") or "",
        entry.get("namespace") or "",
        entry.get("title") or "",
        entry.get("slug") or "",
        *(entry.get("aliases") or []),
        entry.get("statement") or "",
        entry.get("docstring") or "",
        entry.get("explanation") or "",
        entry.get("why_it_matters") or "",
        entry.get("module") or "",
        entry.get("topic") or "",
        *(entry.get("authors") or []),
        entry.get("provenance_label") or "",
        entry.get("provenance_note") or "",
        entry.get("kind") or "",
        entry.get("status") or "",
    ]
    parts.extend(str(ref.get("label")) for ref in entry.get("blueprint_refs") or []
                 if ref.get("label"))
    for fig in entry.get("figures") or []:
        parts.extend(fig.get(f) or "" for f in
                     ("title", "caption", "alt_text", "data_basis", "label"))
    if entry.get("audited_by"):
        parts.append(entry["audited_by"])
    for cit in entry.get("citations") or []:
        parts.extend(cit.get("authors") or [])
        parts.extend(str(cit[f]) for f in ("year", "title", "arxiv", "doi", "relation", "note")
                     if cit.get(f) is not None)
    return " ".join(" ".join(str(p).split()) for p in parts if str(p).strip())


# --------------------------------------------------------------------------
# Paths, topics, source URLs
# --------------------------------------------------------------------------

def normalize_file(file_value, module: str) -> str:
    """Path of the source file relative to GppVerify/, posix style."""
    if file_value:
        path = str(file_value).replace("\\", "/")
        path = re.sub(r"^\./", "", path)
        path = re.sub(r"^GppVerify/", "", path)
        return path
    # Derive from the module name: GppVerify.Shadow.Involution -> Shadow/Involution.lean
    parts = module.split(".")
    if parts and parts[0] == "GppVerify":
        parts = parts[1:]
    return "/".join(parts) + ".lean" if parts else ""


def topic_of(file_rel: str, module: str) -> str:
    """Top-level directory under GppVerify/; 'root' for top-level files."""
    parts = PurePosixPath(file_rel).parts if file_rel else ()
    if len(parts) > 1:
        return parts[0]
    mod_parts = module.split(".")
    if len(mod_parts) > 2 and mod_parts[0] == "GppVerify":
        return mod_parts[1]
    return "root"


def source_url(pinned: str, file_rel: str, line) -> str:
    url = f"https://github.com/{REPO}/blob/{pinned}/GppVerify/{file_rel}"
    if isinstance(line, int) and line > 0:
        url += f"#L{line}"
    return url


# --------------------------------------------------------------------------
# Prose merge
# --------------------------------------------------------------------------

def load_prose(prose_dir: Path | None) -> dict[tuple[str, str], dict]:
    """Load prose files: prose/<topic>.json mapping slug -> prose record.

    Returns {(applies_to, slug): record}. A record may set explanation,
    why_it_matters, entry_state, aliases, authors, citations, figures,
    provenance_label, provenance_note, audited_by and audit_date
    (applies_to: "declaration" by default, or "module"). Only fields
    actually present are merged, so a metadata-only record
    (citations/aliases/provenance, no prose) upgrades nothing.

    Entry-state gate (honesty of prose): written prose is a *draft*
    until it has been audited against the statement. Both prose fields
    present with no state given infers "draft", never prose-complete.
    "prose-complete" is accepted only with an audit marker — audited_by
    (who checked the prose against the statement) and audit_date
    (YYYY-MM-DD) — or by using entry_state "audited" itself, which is
    the explicit audit claim. A prose-complete record without the marker
    is fatal, with the remedy in the message: supply the marker, or
    label the record draft. Unknown fields, unknown entry_state /
    provenance_label values, and malformed citations are likewise fatal:
    prose is the source of truth for entry-state and provenance
    upgrades, so ambiguity there must never pass silently, and a typo
    must never become a claim.
    """
    prose: dict[tuple[str, str], dict] = {}
    if prose_dir is None:
        return prose
    if not prose_dir.is_dir():
        raise EntryError(f"prose directory not found: {prose_dir}")
    for path in sorted(prose_dir.glob("*.json")):
        data = _load_json(path)
        if not isinstance(data, dict):
            raise EntryError(f"{path}: expected an object mapping slug -> prose")
        for slug, rec in data.items():
            if not isinstance(rec, dict):
                raise EntryError(f"{path}: prose for {slug!r} must be an object")
            unknown = sorted(set(rec) - set(PROSE_FIELDS))
            if unknown:
                raise EntryError(
                    f"{path}: prose for {slug!r} has unknown field(s) "
                    f"{unknown}; expected subset of {list(PROSE_FIELDS)}"
                )
            applies_to = rec.get("applies_to", "declaration")
            if applies_to not in ("declaration", "module"):
                raise EntryError(
                    f"{path}: prose for {slug!r} has applies_to "
                    f"{applies_to!r}; expected 'declaration' or 'module'"
                )
            key = (applies_to, slug)
            if key in prose:
                raise EntryError(
                    f"prose slug {slug!r} ({applies_to}) defined twice "
                    f"({prose[key]['_file']} and {path.name})"
                )
            for field in ("explanation", "why_it_matters"):
                if field in rec and rec[field] is not None and (
                        not isinstance(rec[field], str)
                        or not rec[field].strip()):
                    raise EntryError(
                        f"{path}: prose for {slug!r}: {field} must be a "
                        "non-empty string or null"
                    )
            state = rec.get("entry_state")
            if state is not None and state not in ENTRY_STATES:
                raise EntryError(
                    f"{path}: prose for {slug!r} has entry_state {state!r}; "
                    f"expected one of {ENTRY_STATES}"
                )
            if state in ("draft", "prose-complete", "audited") and not (
                rec.get("explanation") and rec.get("why_it_matters")
            ):
                raise EntryError(
                    f"{path}: {slug!r} is {state} but lacks "
                    "explanation and/or why_it_matters"
                )
            audited_by = rec.get("audited_by")
            if audited_by is not None and (
                    not isinstance(audited_by, str) or not audited_by.strip()):
                raise EntryError(
                    f"{path}: prose for {slug!r}: audited_by must be a "
                    "non-empty string or null"
                )
            audit_date = rec.get("audit_date")
            if audit_date is not None:
                valid = isinstance(audit_date, str) and bool(
                    re.fullmatch(r"\d{4}-\d{2}-\d{2}", audit_date))
                if valid:
                    try:
                        datetime.date.fromisoformat(audit_date)
                    except ValueError:
                        valid = False
                if not valid:
                    raise EntryError(
                        f"{path}: prose for {slug!r}: audit_date "
                        f"{audit_date!r} must be a real YYYY-MM-DD date"
                    )
            if state == "prose-complete" and not (audited_by and audit_date):
                raise EntryError(
                    f"{path}: {slug!r} is prose-complete but carries no "
                    "audit marker. Prose is complete only after an audit "
                    "pass against the statement: supply audited_by and "
                    "audit_date, use entry_state 'audited', or label the "
                    "record 'draft' until it has been audited."
                )
            if state is None and rec.get("explanation") and rec.get("why_it_matters"):
                # Written but unaudited: draft, by definition.
                state = "draft"
            context = f"{path.name}: prose for {slug!r}"
            prose[key] = {
                "explanation": rec.get("explanation"),
                "why_it_matters": rec.get("why_it_matters"),
                "entry_state": state,
                "applies_to": applies_to,
                "aliases": _string_list(rec.get("aliases"), f"{context}.aliases"),
                "authors": _string_list(rec.get("authors"), f"{context}.authors"),
                "citations": _validate_citations(rec.get("citations"), context),
                "figures": _validate_figures(rec.get("figures"), context),
                "provenance_label": (
                    _validate_provenance_label(rec["provenance_label"], context)
                    if "provenance_label" in rec else None
                ),
                "provenance_note": rec.get("provenance_note"),
                "audited_by": audited_by.strip() if audited_by else None,
                "audit_date": audit_date,
                "_present": set(rec),
                "_file": path.name,
            }
            if "provenance_note" in rec:
                # Validate shape now; the note text is applied at merge.
                _provenance_note(
                    prose[key]["provenance_label"] or "unclassified-audit-pending",
                    rec["provenance_note"], context)
    return prose


# --------------------------------------------------------------------------
# Generation
# --------------------------------------------------------------------------

def generate(data_dir: Path, out_dir: Path, prose_dir: Path | None,
             pinned_override: str | None) -> dict:
    warnings: list[str] = []

    decl_records = _as_records(
        _load_json(data_dir / "declarations.json"),
        ("declarations", "records", "items", "data"),
        data_dir / "declarations.json",
    )
    module_records = []
    if (data_dir / "modules.json").exists():
        module_records = _as_records(
            _load_json(data_dir / "modules.json"),
            ("modules", "records", "items", "data"),
            data_dir / "modules.json",
        )
    else:
        warnings.append("modules.json is not present, so the generator "
                        "derived the modules from the declarations.")

    counts = {}
    if (data_dir / "counts.json").exists():
        counts = _load_json(data_dir / "counts.json")
        if not isinstance(counts, dict):
            raise EntryError("counts.json: expected a JSON object")

    pinned = pinned_override or _first(
        counts, ("pinned_commit", "pinned", "commit", "sha", "head", "git_commit")
    )
    if not pinned:
        raise EntryError(
            "no pinned commit: counts.json carries none of "
            "pinned_commit/pinned/commit/sha and --pinned was not given. "
            "Source URLs must point at an exact commit."
        )
    pinned = str(pinned)

    # ---- declarations -----------------------------------------------------
    seen_names: Counter = Counter()
    entries: list[dict] = []
    bad_status: Counter = Counter()
    missing_line = 0

    for rec in decl_records:
        name = _first(rec, ("name", "full_name", "decl_name"))
        module = _first(rec, ("module", "module_name"))
        if not name or not module:
            raise EntryError(f"declaration record lacks name/module: {rec!r}")
        name, module = str(name), str(module)
        seen_names[name] += 1

        raw_status = str(_first(rec, ("status", "state"), "")).lower()
        status = STATUS_ALIASES.get(raw_status)
        if status is None:
            bad_status[raw_status or "(missing)"] += 1
            continue

        file_rel = normalize_file(_first(rec, ("file", "path", "filename")), module)
        line = _first(rec, ("line", "line_number", "start_line"))
        if not isinstance(line, int):
            missing_line += 1
            line = None

        # Provisional base slug; the final slug (suffixed only if this
        # name's base slug collides) is assigned after the loop, once the
        # whole declaration set -- hence the collision set -- is known.
        slug = slugify(name)
        # Provenance/authorship: extraction may supply them (validated);
        # otherwise the conservative mechanical default. Never novel.
        context = f"declaration {name!r}"
        prov_ctx = {"module": module,
                    "topic": topic_of(file_rel, module),
                    "kind": str(_first(rec, ("kind", "decl_kind"), "")).lower() or None}
        if rec.get("provenance_label") is not None:
            prov_label = _validate_provenance_label(
                rec["provenance_label"], context)
            if (prov_label == "unclassified-audit-pending"
                    and status in STATUS_PROVENANCE):
                # The mechanical status label is more specific than an
                # extraction "unclassified" and claims no more.
                prov_label, prov_note = _default_provenance(status, prov_ctx)
            else:
                prov_note = _provenance_note(
                    prov_label, rec.get("provenance_note"),
                    "the extraction record", status, prov_ctx)
        else:
            prov_label, prov_note = _default_provenance(status, prov_ctx)
            if rec.get("provenance_note") is not None:
                prov_note = _provenance_note(
                    prov_label, rec["provenance_note"], context, status, prov_ctx)
        entries.append({
            "id": slug,
            "slug": slug,
            "url": f"article.html?slug={slug}",
            "name": name,
            "namespace": _namespace(name),
            "title": plain_title(name),
            "aliases": _string_list(rec.get("aliases"), f"{context}.aliases"),
            "authors": _string_list(rec.get("authors"), f"{context}.authors"),
            "kind": str(_first(rec, ("kind", "decl_kind"), "")).lower() or None,
            "module": module,
            "module_slug": slugify(module),
            "topic": topic_of(file_rel, module),
            "file": file_rel,
            "line": line,
            "statement": _first(rec, ("statement", "signature"), "") or "",
            "docstring": _first(rec, ("docstring", "doc", "doc_string")),
            "status": status,
            "entry_state": "generated",
            "explanation": None,
            "why_it_matters": None,
            "citations": _validate_citations(rec.get("citations"), context),
            "figures": _validate_figures(rec.get("figures"), context),
            "blueprint_refs": _validate_blueprint_refs(
                rec.get("blueprint_refs"), context),
            "provenance_label": prov_label,
            "provenance_note": prov_note,
            "audited_by": None,
            "audit_date": None,
            "search_text": "",  # built after the prose merge
            "_dependency_names": _name_list(
                _first(rec, ("dependencies", "deps", "depends_on"))
            ),
            "dependencies": [],
            "dependents": [],
            "source_url": source_url(pinned, file_rel, line),
        })

    duplicates = [n for n, c in seen_names.items() if c > 1]
    if duplicates:
        raise EntryError(
            "duplicate declaration names in extraction data: "
            + ", ".join(sorted(duplicates)[:20])
            + (f" ... and {len(duplicates) - 20} more" if len(duplicates) > 20 else "")
        )
    if bad_status:
        raise EntryError(
            "unknown declaration status values (expected "
            f"{STATUSES}): {dict(bad_status)}"
        )
    decl_slugs = assign_slugs([e["name"] for e in entries])
    for entry in entries:
        entry["slug"] = entry["id"] = decl_slugs[entry["name"]]
        entry["url"] = f"article.html?slug={entry['slug']}"
    warning = _collision_warning(
        "declaration", [e["name"] for e in entries], decl_slugs)
    if warning:
        warnings.append(warning)
    if missing_line:
        noun = "declaration has" if missing_line == 1 else "declarations have"
        warnings.append(f"{missing_line} {noun} no line number, so the "
                        "corresponding source_url value has no #L anchor.")

    by_name = {e["name"]: e for e in entries}

    # Dependencies (with slugs; unresolved = outside the extracted set, e.g.
    # Mathlib) and dependents (reverse edges within the extracted set).
    unresolved_deps = 0
    for entry in entries:
        deps = []
        for dep_name in entry.pop("_dependency_names"):
            target = by_name.get(dep_name)
            deps.append({
                "name": dep_name,
                "slug": target["slug"] if target else slugify(dep_name),
                "resolved": target is not None,
            })
            if target is None:
                unresolved_deps += 1
            elif target is not entry:
                target["dependents"].append(
                    {"name": entry["name"], "slug": entry["slug"]}
                )
        entry["dependencies"] = sorted(deps, key=lambda d: d["name"])
    for entry in entries:
        # Deduplicate dependents (a dependency listed twice upstream).
        seen = {}
        for dep in entry["dependents"]:
            seen[dep["name"]] = dep
        entry["dependents"] = [seen[k] for k in sorted(seen)]

    entries.sort(key=lambda e: (e["module"], e["line"] or 0, e["name"]))

    # ---- modules ----------------------------------------------------------
    decls_by_module: dict[str, list[dict]] = defaultdict(list)
    for entry in entries:
        decls_by_module[entry["module"]].append(entry)

    module_info: dict[str, dict] = {}
    for rec in module_records:
        module = _first(rec, ("module", "name", "module_name"))
        if not module:
            raise EntryError(f"module record lacks module/name: {rec!r}")
        module = str(module)
        if module in module_info:
            raise EntryError(f"duplicate module record: {module}")
        context = f"module {module!r}"
        prov_ctx = {"module": module,
                    "topic": topic_of(normalize_file(_first(rec, ("file", "path", "filename")), module), module)}
        if rec.get("provenance_label") is not None:
            prov_label = _validate_provenance_label(
                rec["provenance_label"], context)
            prov_note = _provenance_note(
                prov_label, rec.get("provenance_note"),
                "the extraction record", None, prov_ctx)
        else:
            prov_label, prov_note = _default_provenance(None, prov_ctx)
            if rec.get("provenance_note") is not None:
                prov_note = _provenance_note(
                    prov_label, rec["provenance_note"], context, None, prov_ctx)
        module_info[module] = {
            "aliases": _string_list(rec.get("aliases"), f"{context}.aliases"),
            "authors": _string_list(rec.get("authors"), f"{context}.authors"),
            "citations": _validate_citations(rec.get("citations"), context),
            "figures": _validate_figures(rec.get("figures"), context),
            "blueprint_refs": _validate_blueprint_refs(
                rec.get("blueprint_refs"), context),
            "provenance_label": prov_label,
            "provenance_note": prov_note,
            "file": normalize_file(_first(rec, ("file", "path", "filename")), module),
            "imports": _name_list(_first(rec, ("imports", "imported_modules"))),
            "declared_counts": {
                "declarations": _first(rec, ("declaration_count", "decl_count", "count")),
                "proved": _first(rec, ("proved_count", "proved")),
                "stubs": _first(rec, ("stub_count", "stubs")),
            },
            "synthesized": False,
        }
    for module in decls_by_module:
        if module not in module_info:
            warnings.append(f"The module {module} has declarations but no "
                            "record in modules.json, so the generator "
                            "synthesized its module entry.")
            prov_label, prov_note = _default_provenance(
                None, {"module": module,
                       "topic": topic_of(normalize_file(None, module), module)})
            module_info[module] = {
                "aliases": [], "authors": [], "citations": [], "figures": [],
                "provenance_label": prov_label, "provenance_note": prov_note,
                "file": normalize_file(None, module),
                "imports": [],
                "declared_counts": {"declarations": None, "proved": None, "stubs": None},
                "synthesized": True,
            }

    # Same collision rule as declarations, in the module namespace.
    module_slugs = assign_slugs(sorted(module_info))
    warning = _collision_warning(
        "module", sorted(module_info), module_slugs)
    if warning:
        warnings.append(warning)
    for entry in entries:
        entry["module_slug"] = module_slugs[entry["module"]]
    module_entries: list[dict] = []
    for module in sorted(module_info):
        info = module_info[module]
        slug = module_slugs[module]
        decls = sorted(decls_by_module.get(module, []),
                       key=lambda e: (e["line"] or 0, e["name"]))
        status_counts = Counter(e["status"] for e in decls)
        computed = {
            "declarations": len(decls),
            "proved": status_counts.get("proved", 0),
            "stubs": status_counts.get("stub", 0),
        }
        for key, declared in info["declared_counts"].items():
            if isinstance(declared, int) and declared != computed[key]:
                warnings.append(
                    f"For the module {module}, modules.json gives "
                    f"{key}={declared}, while the declaration records give "
                    f"{computed[key]}."
                )
        module_entries.append({
            "id": slug,
            "slug": slug,
            "url": f"module.html?slug={slug}",
            "module": module,
            "namespace": _namespace(module),
            "title": plain_title(module),
            "aliases": info["aliases"],
            "authors": info["authors"],
            "topic": topic_of(info["file"], module),
            "file": info["file"],
            "imports": [
                {"module": imp,
                 "slug": module_slugs.get(imp, slugify(imp)),
                 "resolved": imp in module_info}
                for imp in sorted(set(info["imports"]))
            ],
            "declaration_slugs": [e["slug"] for e in decls],
            "declaration_count": computed["declarations"],
            "proved_count": computed["proved"],
            "stub_count": computed["stubs"],
            "open_count": status_counts.get("open", 0),
            "definition_count": status_counts.get("definition", 0),
            "entry_state": "generated",
            "explanation": None,
            "why_it_matters": None,
            "citations": info["citations"],
            "figures": info.get("figures", []),
            "blueprint_refs": info.get("blueprint_refs", []),
            "provenance_label": info["provenance_label"],
            "provenance_note": info["provenance_note"],
            "audited_by": None,
            "audit_date": None,
            "search_text": "",  # built after the prose merge
            "synthesized": info["synthesized"],
            "source_url": source_url(pinned, info["file"], None),
        })

    # ---- prose merge ------------------------------------------------------
    prose = load_prose(prose_dir)
    decl_by_slug = {e["slug"]: e for e in entries}
    module_by_slug = {m["slug"]: m for m in module_entries}
    stale = []
    for (applies_to, slug), rec in prose.items():
        target = (module_by_slug if applies_to == "module"
                  else decl_by_slug).get(slug)
        if target is None:
            stale.append(f"{slug} ({applies_to}, {rec['_file']})")
            continue
        present = rec["_present"]
        # Only fields actually present replace the generated defaults;
        # a metadata-only record leaves prose and entry_state untouched.
        for field in ("explanation", "why_it_matters",
                      "aliases", "authors", "citations", "figures",
                      "audited_by", "audit_date"):
            if field in present:
                target[field] = rec[field]
        if "provenance_label" in present:
            target["provenance_label"] = rec["provenance_label"]
            target["provenance_note"] = _provenance_note(
                rec["provenance_label"], rec.get("provenance_note"),
                f"prose file {rec['_file']}", target.get("status"),
                {"module": target.get("module"), "topic": target.get("topic"),
                 "kind": target.get("kind")})
        elif "provenance_note" in present:
            target["provenance_note"] = _provenance_note(
                target["provenance_label"], rec["provenance_note"],
                f"prose file {rec['_file']}", target.get("status"),
                {"module": target.get("module"), "topic": target.get("topic"),
                 "kind": target.get("kind")})
        if rec["entry_state"] is not None:
            target["entry_state"] = rec["entry_state"]
    if stale:
        raise EntryError(
            "prose keyed by slug(s) with no matching entry (renamed or "
            "removed declaration?): " + ", ".join(sorted(stale))
        )

    # Search text last, so it includes merged explanation/aliases/authors/
    # citations/provenance exactly as the entry will be displayed.
    for entry in entries + module_entries:
        entry["search_text"] = _build_search_text(entry)

    # ---- coverage ---------------------------------------------------------
    def citation_coverage(records: list[dict]) -> dict:
        with_citations = sum(1 for e in records if e["citations"])
        return {
            "entries_with_citations": with_citations,
            "entries_total": len(records),
            "citations_total": sum(len(e["citations"]) for e in records),
            "fraction_with_citations": (
                round(with_citations / len(records), 6) if records else 0.0
            ),
        }

    def summarise(decls: list[dict], mods: list[dict]) -> dict:
        return {
            "declarations": len(decls),
            "modules": len(mods),
            "proved": sum(1 for e in decls if e["status"] == "proved"),
            "stubs": sum(1 for e in decls if e["status"] == "stub"),
            "open": sum(1 for e in decls if e["status"] == "open"),
            "definitions": sum(1 for e in decls if e["status"] == "definition"),
            "by_kind": dict(sorted(Counter(e["kind"] or "(unknown)"
                                           for e in decls).items())),
            "entry_states": {s: sum(1 for e in decls if e["entry_state"] == s)
                             for s in ENTRY_STATES},
            "module_entry_states": {s: sum(1 for m in mods
                                           if m["entry_state"] == s)
                                    for s in ENTRY_STATES},
            # Every label in the enum, zeros included, so absence of a
            # label (above all gpp-native-novel) is visible, not implied.
            "provenance_labels": {
                label: sum(1 for e in decls
                           if e["provenance_label"] == label)
                for label in PROVENANCE_LABELS
            },
            "module_provenance_labels": {
                label: sum(1 for m in mods
                           if m["provenance_label"] == label)
                for label in PROVENANCE_LABELS
            },
            "citation_coverage": citation_coverage(decls),
            "module_citation_coverage": citation_coverage(mods),
            "figure_coverage": {
                "entries_with_figures": sum(
                    1 for e in decls if e.get("figures")),
                "figures_total": sum(
                    len(e.get("figures") or []) for e in decls),
                "modules_with_figures": sum(
                    1 for m in mods if m.get("figures")),
                "module_figures_total": sum(
                    len(m.get("figures") or []) for m in mods),
            },
        }

    topics = sorted({e["topic"] for e in entries}
                    | {m["topic"] for m in module_entries})
    per_topic = {
        topic: summarise(
            [e for e in entries if e["topic"] == topic],
            [m for m in module_entries if m["topic"] == topic],
        )
        for topic in topics
    }

    totals = summarise(entries, module_entries)
    cross_check = {}
    count_fields = {
        "modules": ("modules", "module_count"),
        "declarations": ("declarations", "declaration_count", "total_declarations"),
        "proved": ("proved", "proved_count"),
        "stubs": ("stubs", "stub_count"),
        "axioms": ("axioms", "axiom_count"),
        "sorries": ("sorries", "sorry_count"),
    }
    for field, keys in count_fields.items():
        declared = _first(counts, keys)
        if isinstance(declared, int):
            computed = totals.get(field)
            cross_check[field] = {
                "counts_json": declared,
                "computed": computed,
                "match": (declared == computed) if computed is not None else None,
            }
            if computed is not None and declared != computed:
                warnings.append(
                    f"counts.json gives {field}={declared}, while the "
                    f"records give {computed}."
                )

    coverage = {
        "pinned_commit": pinned,
        "source_repo": REPO,
        "totals": totals,
        "per_topic": per_topic,
        "unresolved_dependencies": unresolved_deps,
        "counts_cross_check": cross_check,
        "warnings": warnings,
    }

    # ---- write (all validation passed; write atomically per file) ---------
    out_dir.mkdir(parents=True, exist_ok=True)
    for filename, payload in (
        ("entries.json", entries),
        ("module-entries.json", module_entries),
        ("coverage.json", coverage),
    ):
        tmp = out_dir / (filename + ".tmp")
        tmp.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
                       encoding="utf-8")
        tmp.replace(out_dir / filename)

    return coverage


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "data_dir", nargs="?", type=Path,
        default=SCRIPT_DIR.parent / "extraction" / "data",
        help="extraction data directory (default: ../extraction/data)",
    )
    parser.add_argument(
        "--out-dir", type=Path, default=SCRIPT_DIR / "data",
        help="output directory (default: entries/data)",
    )
    parser.add_argument(
        "--prose-dir", type=Path, default=None,
        help="prose directory (default: entries/prose if it exists)",
    )
    parser.add_argument("--no-prose", action="store_true",
                        help="ignore prose files; every entry stays generated")
    parser.add_argument("--pinned", default=None,
                        help="pinned GPPVerify commit (overrides counts.json)")
    args = parser.parse_args(argv)

    prose_dir = None
    if not args.no_prose:
        prose_dir = args.prose_dir or (
            SCRIPT_DIR / "prose" if (SCRIPT_DIR / "prose").is_dir() else None
        )

    try:
        coverage = generate(args.data_dir, args.out_dir, prose_dir, args.pinned)
    except EntryError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    totals = coverage["totals"]
    print(f"pinned commit: {coverage['pinned_commit']}")
    print(f"declarations: {totals['declarations']} "
          f"(proved {totals['proved']}, stubs {totals['stubs']}, "
          f"open {totals['open']}, definitions {totals['definitions']})")
    print(f"modules: {totals['modules']}  topics: {len(coverage['per_topic'])}")
    print(f"entry states: {totals['entry_states']}")
    print("provenance labels: " + ", ".join(
        f"{label}={count}" for label, count in totals["provenance_labels"].items()
        if count))
    cc = totals["citation_coverage"]
    print(f"citation coverage: {cc['entries_with_citations']}/"
          f"{cc['entries_total']} declarations with >=1 citation "
          f"({cc['citations_total']} citations total)")
    print(f"wrote {args.out_dir}/entries.json, module-entries.json, coverage.json")
    for warning in coverage["warnings"]:
        print(f"WARNING: {warning}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
