#!/usr/bin/env python3
"""Convert the three prose batches into entries/prose/<topic>.json.

The prose lanes wrote statement records keyed by declaration name, in three
related but different schemas. This converter matches every record by
declaration name against the extraction, computes the entry slug with the
generator's own slug logic (generate_entries.assign_slugs, so collision
suffixes agree), normalizes free-text provenance labels to the generator
enum, and structures citations without inventing any bibliographic field:
unknown years, titles, and identifiers stay null, and the original relation
or reference text is preserved in the citation ``note`` field. A citation
that is only an unknown placeholder is not carried over as a citation at
all, because counting it would inflate citation coverage; the gap is
recorded in the provenance note instead.

Audit markers are honest about who checked what. Batches 1 and 2 were
audited by the GPPWiki audit lane (prose/AUDIT-batches-1-2.md), so their
prose-complete records carry audited_by "GPPWiki audit lane". Batch 3
states in prose/rest/COVERAGE.md that every explanation was audited
against its quoted statement by the batch itself, so its prose-complete
records carry audited_by "batch self-audit", which names that weaker
check exactly. Draft records stay draft and carry no audit marker.

Run from the gppwiki-build root or the entries directory:

    python3 entries/convert_prose_batches.py

Then regenerate the entries:

    cd entries && python3 generate_entries.py
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generate_entries import assign_slugs, topic_of, normalize_file  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
AUDIT_DATE = "2026-12-18"

BATCHES = [
    # (batch directory, audited_by for prose-complete records)
    ("rh", "GPPWiki audit lane"),
    ("celestial-sm-ym-string", "GPPWiki audit lane"),
    ("rest", "batch self-audit"),
]

LABEL_MAP = {
    "gpp formalization of known result": "gpp-formalization-known",
    "gpp formalization of known result (conditional on named open proposition)":
        "gpp-formalization-known",
    "classical transcribed": "classical-transcribed",
    "classical transcribed (conditional on named open proposition)":
        "classical-transcribed",
    "falsifier/no-go": "falsifier-nogo",
    "definition/construction": "definition-construction",
    "conjecture/named open proposition": "conjecture-open",
    "gpp-native novel result": "gpp-native-novel",
    "stub": "stub",
}

# Three prose records name the declaration with a shorter or longer
# namespace than the extraction records. The quoted statements are the
# same declarations, verified at conversion time, so the names are
# aliased explicitly here rather than matched by a fuzzy rule.
NAME_ALIASES = {
    "GppShadowTheory.principalSeries_of_shadowTheory":
        "GppShadowTheory.ShadowTheory.principalSeries_of_shadowTheory",
    "GppShadowTheory.gram_im_eq_zero":
        "GppShadowTheory.ShadowTheory.gram_im_eq_zero",
    "GppTransferGap.TransferData.no_uniform_gap_diag_family":
        "GppTransferGap.no_uniform_gap_diag_family",
}

# Figure attachments to real entries, following the figures lane manifest.
# The four-hemispheres schematic and the counts plot stay on concept
# articles, because no single declaration carries those claims.
ENTRY_FIGURES = {
    "GppShadowTheory.riemannHypothesis_of_s_eq_delta":
        ["dependency-riemann-hypothesis-of-s-eq-delta"],
    "GppConstantWeightObstruction.no_constant_weight_of_ratio_separation":
        ["e-corr-constant-weight-ratios"],
    "GppConformalShadow.shadow_shadow": ["shadow-involution-strip"],
    "GppConformalShadowPrincipalSeries.conformalShadow_involutive":
        ["shadow-involution-strip"],
    "GppCayleyShadowAdjointBridge.beta_shadow_eq_inv": ["disk-coordinate"],
}


def load_figures() -> dict:
    manifest = ROOT / "figures" / "figures.json"
    if not manifest.exists():
        return {}
    out = {}
    for fig in json.loads(manifest.read_text())["figures"]:
        fig = dict(fig)
        fig["src"] = "assets/figures/" + Path(fig["src"]).name
        out[fig["id"]] = fig
    return out


def split_authors(value) -> list[str]:
    """Authors as a list; an unknown author yields no author claim."""
    if value is None:
        return []
    if isinstance(value, list):
        return [a.strip() for a in value if a and a.strip()
                and "unknown" not in a.lower()]
    text = str(value).strip()
    if not text or text.lower().startswith("unknown"):
        return []
    # "Daniel Toupin / Golden Physics Project, with Claude Code assistance"
    # is one recorded attribution string; keep it whole rather than guess
    # at a split. The celestial "A and B" form is split, because the
    # conjunction there joins two named people.
    if " and " in text and "/" not in text and "," not in text.split(" and ")[0]:
        return [p.strip() for p in text.split(" and ") if p.strip()]
    if ", " in text and " and " in text:
        parts = [p.strip() for p in text.replace(" and ", ", ").split(", ")]
        return [p for p in parts if p]
    return [text]


def relation_for(text: str, title: str | None) -> str:
    low = (text + " " + (title or "")).lower()
    if "mathlib" in low and ("import" in low or "api" in low or "library" in low):
        return "imported"
    if "gpp" in low or "toupin" in low or "museresearch" in low \
            or "golden physics" in low or "on the nature of nature" in low \
            or "which way is forward" in low or "s = δ" in low \
            or "shadow euler" in low or "holographic chain" in low:
        return "gpp-paper"
    if "blueprint" in low and "cited in" in low and "context" in low:
        return "blueprint"
    return "primary-source"


def structured_citation(authors, year, title, arxiv, doi, url, note):
    if isinstance(year, str):
        match = re.search(r"\b(1[5-9]\d\d|20\d\d)\b", year)
        year = int(match.group(1)) if match and "unknown" not in year.lower() else None
    if title and title.strip().lower().startswith("unknown"):
        title = None
    return {
        "authors": authors,
        "year": year if isinstance(year, int) else None,
        "title": title.strip() if isinstance(title, str) and title.strip() else None,
        "arxiv": arxiv, "doi": doi, "url": url,
        "relation": relation_for(note or "", title),
        "note": note.strip() if isinstance(note, str) and note.strip() else None,
    }


def convert_citations(record: dict) -> tuple[list[dict], list[str]]:
    """Return (citations, gap notes for dropped unknown placeholders)."""
    out, gaps = [], []
    for cit in record.get("citations") or []:
        if isinstance(cit, str):
            text = cit.strip()
            if re.search(r"\(primary (citation|author)[^)]*unknown", text, re.I) \
                    or text.lower().endswith("(primary citation unknown from source)"):
                gaps.append(
                    "The primary citation for this entry is unknown from the "
                    f"source record, which names it only as: {text}.")
                continue
            arxiv = None
            m = re.search(r"arXiv:(\d{4}\.\d{4,5})", text)
            if m:
                arxiv = m.group(1)
            year = None
            m = re.search(r"\((\d{4})", text)
            if m:
                year = int(m.group(1))
            out.append(structured_citation(
                [], year, text, arxiv, None, None,
                "Citation as recorded in the module header or in-tree "
                "document; structured bibliographic fields beyond what "
                "this text states have not yet been audited."))
            continue
        authors = split_authors(cit.get("authors"))
        title = cit.get("title")
        ref = cit.get("ref")
        note = cit.get("relation") or ref
        if (not authors and not cit.get("arxiv") and not cit.get("doi")
                and (not title or str(title).lower().startswith("unknown"))):
            gaps.append(
                "No citation is recorded in the source for this declaration, "
                "and the citation fields are unknown until a source is cited.")
            continue
        year = cit.get("year")
        if (not cit.get("arxiv") and not cit.get("doi") and not cit.get("url")
                and (not title or str(title).lower().startswith("unknown"))
                and not (authors and isinstance(year, int))):
            gaps.append(
                "The source record names a citation that does not yet "
                f"identify a work: authors {cit.get('authors')!r}, year "
                f"{year!r}, title {title!r}, reference {ref!r}. The "
                "bibliographic fields are unknown until a source is cited.")
            continue
        arxiv = cit.get("arxiv")
        doi = cit.get("doi")
        if ref:
            m = re.search(r"arXiv:(\d{4}\.\d{4,5})", ref)
            if m and not arxiv:
                arxiv = m.group(1)
            m = re.search(r"10\.\d{4,9}/[^\s;]+", ref)
            if m and not doi:
                doi = m.group(0)
        out.append(structured_citation(
            authors, cit.get("year"), title, arxiv, doi, cit.get("url"), note))
    return out, gaps


def main() -> int:
    declarations = json.loads(
        (ROOT / "extraction" / "data" / "declarations.json").read_text())
    if isinstance(declarations, dict):
        declarations = declarations["declarations"]
    slugs = assign_slugs([d["name"] for d in declarations])
    by_name = {d["name"]: d for d in declarations}
    figures = load_figures()

    per_topic: dict[str, dict] = defaultdict(dict)
    stats = Counter()
    unmatched = []
    for batch, audited_by in BATCHES:
        data = json.loads((ROOT / "prose" / batch / "statements.json").read_text())
        records = data["statements"] if isinstance(data, dict) else data
        for record in records:
            name = NAME_ALIASES.get(record["name"], record["name"])
            decl = by_name.get(name)
            if decl is None:
                unmatched.append(f"{batch}: {name}")
                continue
            slug = slugs[name]
            topic = topic_of(normalize_file(decl.get("file"), decl["module"]),
                             decl["module"])
            label_raw = str(record["provenance_label"]).strip()
            label = LABEL_MAP.get(label_raw.lower(), label_raw)
            citations, gaps = convert_citations(record)
            note = (record.get("provenance_note") or "").strip()
            if not note:
                note = (f"The provenance label was recorded by prose batch "
                        f"{batch} from the module header and blueprint at the "
                        f"pinned commit. The original label read "
                        f"\"{label_raw}\".")
            elif label_raw.lower() in LABEL_MAP and \
                    "conditional on named open proposition" in label_raw.lower():
                note += (" The recorded label stated that the result is "
                         "conditional on a named open proposition.")
            for gap in gaps:
                note += " " + gap
            for flag in record.get("audit_flags") or []:
                note += f" Audit flag: {flag}."
            aliases = record.get("aliases") or []
            if record.get("search_terms"):
                aliases = [record["search_terms"]]
            authors = split_authors(record.get("authors"))
            prose = {
                "explanation": record["explanation"].strip(),
                "why_it_matters": record["why_it_matters"].strip(),
                "entry_state": record["entry_state"],
                "aliases": aliases,
                "provenance_label": label,
                "provenance_note": note,
            }
            if authors:
                prose["authors"] = authors
            if citations:
                prose["citations"] = citations
            if record["entry_state"] == "prose-complete":
                prose["audited_by"] = audited_by
                prose["audit_date"] = AUDIT_DATE
            fig_ids = ENTRY_FIGURES.get(name, [])
            figs = [figures[f] for f in fig_ids if f in figures]
            if figs:
                prose["figures"] = figs
            if slug in per_topic[topic]:
                raise SystemExit(f"duplicate prose slug {slug} in {topic}")
            per_topic[topic][slug] = prose
            stats[(batch, record["entry_state"])] += 1
            stats[("topic", topic)] += 1

    if unmatched:
        raise SystemExit("unmatched declaration names:\n" + "\n".join(unmatched))

    out_dir = ROOT / "entries" / "prose"
    out_dir.mkdir(exist_ok=True)
    for topic in sorted(per_topic):
        path = out_dir / f"{topic}.json"
        path.write_text(json.dumps(per_topic[topic], indent=2,
                                   ensure_ascii=False, sort_keys=True) + "\n")
        print(f"{path.name}: {len(per_topic[topic])} records")
    for key in sorted(stats):
        print(key, stats[key])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
