#!/usr/bin/env python3
"""Extract GPPWiki encyclopedia data from the current GPPVerify main.

Source of truth is the GitHub API at a pinned commit of
GoldenPhysicsProject/GPPVerify. Local clones are never read.

Pipeline:
  1. Resolve the ref (default: main) to a commit SHA via the GitHub API.
  2. Fetch the recursive git tree for that SHA.
  3. Download every .lean file under GppVerify/ (plus GppVerify.lean and the
     count-validation surfaces) in one tarball request, populating
     cache/<blob-sha>.<ext> so reruns only fetch blobs they have not seen.
     Every cached file is verified against its git blob SHA.
  4. Parse declarations, imports, docstrings, stubs, axioms and sorries.
  5. Write data/declarations.json, data/modules.json, data/counts.json and
     data/graph.json.

Authentication: the bridge PAT at ~/.config/turbo-bridge-keys/github-pat.token
is passed to curl through a config on stdin (curl -K -). It never appears in
argv, files or logs. urllib is not used: it loses the Authorization header
through the egress proxy.

Counting rule: the headline module/proved/stub/axiom counts follow the
repository's own published-count rule (scripts/check_landing_claims.py
tree_counts() + scripts/check_stub_naming.py declarations()/STUB), replicated
exactly in gate_rule_counts() below and validated against the numbers stated
in README.md / index.html / llms.txt / CITATION.cff / blueprint at the same
pinned commit. The encyclopedia extraction itself is broader (it also records
attribute-prefixed, private/protected and indented declarations the gate
parser does not count); counts.json reconciles the two exactly.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import tarfile
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE / "cache"
DATA = HERE / "data"
REPO = "GoldenPhysicsProject/GPPVerify"
PAT_FILE = Path.home() / ".config/turbo-bridge-keys/github-pat.token"

# Surfaces used only to validate published counts at the pinned commit.
VALIDATION_PATHS = [
    "README.md",
    "index.html",
    "llms.txt",
    "CITATION.cff",
    "blueprint/src/web.tex",
    "scripts/sync_published_counts.py",
    "scripts/check_landing_claims.py",
    "scripts/check_stub_naming.py",
    "scripts/landing_status.py",
    "status.json",
]

DECL_KINDS = (
    "theorem", "lemma", "def", "structure", "class", "instance",
    "abbrev", "inductive", "axiom", "opaque", "alias",
)

# ---------------------------------------------------------------------------
# GitHub access (curl only; token via stdin config)
# ---------------------------------------------------------------------------

def _curl(url: str, accept: str, out_file: Path | None = None) -> bytes:
    token = PAT_FILE.read_text(encoding="utf-8").strip()
    config = (
        f'header = "Authorization: token {token}"\n'
        f'header = "Accept: {accept}"\n'
    )
    cmd = ["curl", "-sS", "-f", "-L", "-K", "-"]
    if out_file is not None:
        cmd += ["-o", str(out_file)]
    cmd.append(url)
    proc = subprocess.run(cmd, input=config.encode(), capture_output=True)
    if proc.returncode != 0:
        raise SystemExit(
            f"curl failed ({proc.returncode}) for {url}: "
            f"{proc.stderr.decode(errors='replace')[:400]}"
        )
    return proc.stdout


def api_json(url: str) -> dict:
    return json.loads(_curl(url, "application/vnd.github+json"))


def blob_sha(content: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(content)).encode() + b"\0" + content).hexdigest()


def cache_path(sha: str, path: str) -> Path:
    suffix = Path(path).suffix or ".blob"
    return CACHE / f"{sha}{suffix}"


def fetch_tree(ref: str) -> tuple[str, list[dict]]:
    if ref == "main":
        branch = api_json(f"https://api.github.com/repos/{REPO}/branches/main")
        sha = branch["commit"]["sha"]
    else:
        commit = api_json(f"https://api.github.com/repos/{REPO}/commits/{ref}")
        sha = commit["sha"]
    tree = api_json(
        f"https://api.github.com/repos/{REPO}/git/trees/{sha}?recursive=1"
    )
    if tree.get("truncated"):
        raise SystemExit("recursive tree response was truncated; refusing to extract a partial tree")
    return sha, tree["tree"]


def wanted_entries(tree: list[dict]) -> list[dict]:
    wanted = []
    for entry in tree:
        if entry["type"] != "blob":
            continue
        path = entry["path"]
        if (
            (path.startswith("GppVerify/") and path.endswith(".lean"))
            or path == "GppVerify.lean"
            or (path.startswith("blueprint/") and path.endswith(".tex"))
            or path in VALIDATION_PATHS
            or path.endswith("/status.json")
        ):
            wanted.append(entry)
    return sorted(wanted, key=lambda e: e["path"])


def ensure_cached(sha: str, entries: list[dict]) -> dict[str, Path]:
    """Return {repo path: cache file}, downloading one tarball if needed."""
    CACHE.mkdir(parents=True, exist_ok=True)
    paths: dict[str, Path] = {}
    missing: list[dict] = []
    for entry in entries:
        cached = cache_path(entry["sha"], entry["path"])
        if cached.exists() and blob_sha(cached.read_bytes()) == entry["sha"]:
            paths[entry["path"]] = cached
        else:
            missing.append(entry)
    if missing:
        print(f"cache: {len(paths)} hits, {len(missing)} misses; fetching tarball for {sha}")
        tmp = CACHE / f".tarball-{sha}.tmp"
        _curl(
            f"https://api.github.com/repos/{REPO}/tarball/{sha}",
            "application/vnd.github+json",
            out_file=tmp,
        )
        by_path = {e["path"]: e for e in missing}
        try:
            with tarfile.open(tmp, "r:gz") as tar:
                for member in tar:
                    if not member.isfile():
                        continue
                    # Members are prefixed with <owner>-<repo>-<shortsha>/
                    rel = member.name.split("/", 1)[1] if "/" in member.name else member.name
                    entry = by_path.get(rel)
                    if entry is None:
                        continue
                    content = tar.extractfile(member).read()
                    if blob_sha(content) != entry["sha"]:
                        raise SystemExit(f"blob sha mismatch for {rel}")
                    dest = cache_path(entry["sha"], rel)
                    dest.write_bytes(content)
                    paths[rel] = dest
        finally:
            tmp.unlink(missing_ok=True)
        still_missing = [e["path"] for e in missing if e["path"] not in paths]
        if still_missing:
            raise SystemExit(f"tarball did not contain: {still_missing[:10]}")
    else:
        print(f"cache: all {len(paths)} files hit; no download")
    return paths


# ---------------------------------------------------------------------------
# Lean source handling
# ---------------------------------------------------------------------------

def strip_comments(src: str) -> str:
    """Blank out Lean comments, preserving length and newlines exactly.

    Handles nested /- -/ block comments (docstrings included) and -- line
    comments. String literals are preserved verbatim so a "--" inside a
    string does not start a comment; a "/-" inside a string likewise.
    """
    out = list(src)
    i, n, depth = 0, len(src), 0
    while i < n:
        if depth:
            if src.startswith("/-", i):
                depth += 1
                out[i] = out[i + 1] = " "
                i += 2
            elif src.startswith("-/", i):
                depth -= 1
                out[i] = out[i + 1] = " "
                i += 2
            else:
                if src[i] != "\n":
                    out[i] = " "
                i += 1
        elif src.startswith("/-", i):
            depth = 1
            out[i] = out[i + 1] = " "
            i += 2
        elif src.startswith("--", i):
            j = src.find("\n", i)
            if j < 0:
                j = n
            for k in range(i, j):
                out[k] = " "
            i = j
        elif src[i] == '"':
            i += 1
            while i < n and src[i] != '"':
                if src[i] == "\\":
                    i += 1
                i += 1
            i += 1
        else:
            i += 1
    return "".join(out)


def docstrings(src: str) -> list[tuple[int, int, str]]:
    """Return (start_line, end_line, text) for each /-- ... -/ docstring."""
    docs = []
    i, n = 0, len(src)
    while i < n:
        j = src.find("/--", i)
        if j < 0:
            break
        # /-- is a docstring; /--- or /--/ edge shapes are not treated specially.
        depth, k = 1, j + 3
        while k < n and depth:
            if src.startswith("/-", k):
                depth += 1
                k += 2
            elif src.startswith("-/", k):
                depth -= 1
                k += 2
            else:
                k += 1
        text = src[j + 3:k - 2].strip()
        docs.append((src.count("\n", 0, j) + 1, src.count("\n", 0, k) + 1, text))
        i = k
    return docs


# Lean identifiers in this tree use Greek letters and subscript digits
# (q₁, deriv_φ, φ_continuous); truncating at those would manufacture
# duplicate names, so they are part of the identifier character class.
IDENT = (
    r"[A-Za-z_Ͱ-Ͽἀ-῿ℓ]"
    r"[A-Za-z0-9_'!?Ͱ-Ͽἀ-῿₀-₉ℓ]*"
)
DECL_RE = re.compile(
    r"^(?P<indent>[ \t]*)"
    r"(?:@\[[^\]]*\][ \t]*)*"
    r"(?P<mods>(?:(?:private|protected|noncomputable|partial|unsafe|scoped|local)[ \t]+)*)"
    r"(?P<kind>" + "|".join(DECL_KINDS) + r"|example)\b"
    r"(?:[ \t]+(?P<name>«[^»]+»|" + IDENT + r"(?:\." + IDENT + r")*))?",
    re.M,
)
NAMESPACE_RE = re.compile(r"^[ \t]*namespace[ \t]+(" + IDENT + r"(?:\." + IDENT + r")*)[ \t]*$", re.M)
SECTION_RE = re.compile(r"^[ \t]*section(?:[ \t]+(" + IDENT + r"))?[ \t]*$", re.M)
END_RE = re.compile(r"^[ \t]*end(?:[ \t]+(" + IDENT + r"(?:\." + IDENT + r")*))?[ \t]*$", re.M)
IMPORT_RE = re.compile(r"^[ \t]*(?:public[ \t]+|private[ \t]+)?import[ \t]+(.+?)[ \t]*$", re.M)
# Lines that end a declaration chunk without starting a recorded declaration.
BOUNDARY_RE = re.compile(
    r"^[ \t]*(?:namespace\b|section\b|end\b|variable\b|open\b|attribute\b|export\b|"
    r"universe\b|set_option\b|mutual\b|#|/--|@\[)",
    re.M,
)

# The repository gate's stub pattern, verbatim from scripts/check_stub_naming.py
# at the pinned commit: conclusion `True` under any binders, trivial proof.
STUB_RE = re.compile(
    r":\s*True\s*:=\s*(?:by\s+)?trivial\b"
    r"|∀\s*\(_\s*:\s*True\)\s*,\s*True\s*:="
    r"|:\s*(?:∀[^,]*,\s*)*True\s*:=\s*(?:(?:by|fun|intro|=>|_|;)\s*)*trivial\b"
)


def statement_text(raw: str, stripped: str, start: int, chunk_end: int, kind: str) -> str:
    """Signature text from the declaration keyword up to := / where / chunk end."""
    depth = 0
    i = start
    end = chunk_end
    while i < chunk_end:
        c = stripped[i]
        if c in "([{⟨":
            depth += 1
        elif c in ")]}⟩":
            depth = max(0, depth - 1)
        elif depth == 0:
            if stripped.startswith(":=", i):
                end = i
                break
            if kind in ("structure", "class", "inductive", "instance") and re.match(r"where\b", stripped[i:]):
                end = i
                break
            if kind == "inductive" and c == "|" and (i == 0 or stripped[i - 1] == "\n"):
                end = i
                break
            if kind == "def" and c == "|" and (i == 0 or stripped[i - 1] == "\n"):
                # Pattern-matching definition without :=.
                end = i
                break
        i += 1
    return raw[start:end].strip()


ARXIV_RE = re.compile(r"\barXiv[:\s]*\d{4}\.\d{4,5}(?:v\d+)?\b|\barXiv[:\s]*[a-z-]+(?:\.[A-Z]{2})?/\d{7}(?:v\d+)?\b", re.I)
DOI_RE = re.compile(r"\b10\.\d{4,9}/[^\s\"'<>)\]]+")
AUTHOR_YEAR_RE = re.compile(
    r"\b[A-Z][A-Za-zÀ-ÿ'’-]+(?:\s+(?:&|and)\s+[A-Z][A-Za-zÀ-ÿ'’-]+)?"
    r"(?:\s+et\s+al\.)?\s*\(\d{4}[a-z]?\)"
)


def citation_hints(text: str) -> list[dict]:
    """Verbatim citation hints (arXiv ids, DOIs, author-year) found in text.

    Extracted exactly as written; nothing is inferred or completed.
    """
    hints: list[dict] = []
    seen: set[tuple[str, str]] = set()
    for kind, pattern in (
        ("arxiv", ARXIV_RE), ("doi", DOI_RE), ("author_year", AUTHOR_YEAR_RE),
    ):
        for m in pattern.finditer(text or ""):
            value = m.group(0).strip().rstrip(".,;")
            if (kind, value) not in seen:
                seen.add((kind, value))
                hints.append({"type": kind, "text": value})
    return hints


def file_authors(raw: str) -> tuple[list[str], list[str]]:
    """(authors, verbatim header lines) from the file header comment."""
    authors: list[str] = []
    header_lines: list[str] = []
    in_block_comment = False
    for line in raw.split("\n")[:40]:
        stripped_line = line.strip()
        if in_block_comment:
            if "-/" in stripped_line:
                in_block_comment = False
        elif stripped_line.startswith("/-"):
            in_block_comment = "-/" not in stripped_line[2:]
        elif stripped_line and not stripped_line.startswith("--"):
            break  # first code line: the header block is over
        cleaned = stripped_line.lstrip("/-").rstrip("-/").strip()
        m = re.match(r"(?i)(?:copyright(?:\s*\(c\))?\s*(?:\d{4}\s*)?|authors?\s*:\s*)(.+)", cleaned)
        if m:
            header_lines.append(cleaned)
            value = m.group(1).strip().rstrip(".")
            # Drop trailing licence / rights boilerplate from the name list.
            value = re.split(r"(?i)\.\s+(?:all rights|released|licensed)", value)[0]
            # Split on commas / "and" only outside parentheses, so a
            # parenthetical credit stays attached to its author verbatim.
            parts, depth, current = [], 0, ""
            i = 0
            while i < len(value):
                c = value[i]
                if c == "(":
                    depth += 1
                elif c == ")":
                    depth -= 1
                if depth == 0 and (c == "," or value.startswith(" and ", i)):
                    parts.append(current)
                    current = ""
                    i += 1 if c == "," else 5
                    continue
                current += c
                i += 1
            parts.append(current)
            for name in parts:
                name = name.strip().rstrip(";").strip()
                if name and name not in authors:
                    authors.append(name)
    return authors, header_lines


NOTATION_RE = re.compile(
    r"^[ \t]*(?:scoped[ \t]+|local[ \t]+)?"
    r"(notation|infixl|infixr|infix|prefix|postfix)\b.*$",
    re.M,
)


def topic_of(path: str) -> str:
    parts = path.split("/")
    if len(parts) >= 3 and parts[0] == "GppVerify":
        return parts[1]
    return "GppVerify"


def parse_file(path: str, module: str, raw: str) -> dict:
    stripped = strip_comments(raw)
    lines = raw.split("\n")
    docs = docstrings(raw)
    doc_by_end = {end: (start, text) for start, end, text in docs}

    imports: list[str] = []
    for m in IMPORT_RE.finditer(stripped):
        imports.extend(m.group(1).split())

    # Namespace/section stack events and declaration starts, in source order.
    events: list[tuple[int, str, object]] = []
    for m in NAMESPACE_RE.finditer(stripped):
        events.append((m.start(), "namespace", m.group(1)))
    for m in SECTION_RE.finditer(stripped):
        events.append((m.start(), "section", m.group(1)))
    for m in END_RE.finditer(stripped):
        events.append((m.start(), "end", m.group(1)))
    decl_matches = list(DECL_RE.finditer(stripped))
    for m in decl_matches:
        events.append((m.start(), "decl", m))
    events.sort(key=lambda e: e[0])

    # Chunk boundaries: every declaration start and every command boundary.
    boundary_starts = sorted(
        {m.start() for m in decl_matches}
        | {m.start() for m in BOUNDARY_RE.finditer(stripped)}
    )

    def chunk_end(start: int) -> int:
        for b in boundary_starts:
            if b > start:
                return b
        return len(stripped)

    stack: list[tuple[str, str | None]] = []
    declarations: list[dict] = []
    examples = 0
    for _pos, event_kind, payload in events:
        if event_kind == "namespace":
            stack.append(("namespace", payload))
        elif event_kind == "section":
            stack.append(("section", payload))
        elif event_kind == "end":
            name = payload
            if name:
                # Pop up to and including the matching namespace/section.
                for idx in range(len(stack) - 1, -1, -1):
                    if stack[idx][1] == name or (
                        stack[idx][0] == "namespace"
                        and stack[idx][1]
                        and (stack[idx][1] == name or stack[idx][1].endswith("." + name))
                    ):
                        del stack[idx:]
                        break
                else:
                    if stack:
                        stack.pop()
            elif stack:
                stack.pop()
        else:
            m = payload
            kind = m.group("kind")
            line = stripped.count("\n", 0, m.start()) + 1
            if kind == "example":
                examples += 1
                continue
            name = m.group("name")
            anonymous = name is None
            namespace = ".".join(n for t, n in stack if t == "namespace" and n)
            if anonymous:
                full_name = f"{module}.{kind}_{line}"
            elif name.startswith("_root_."):
                full_name = name[len("_root_."):]
            elif namespace:
                full_name = f"{namespace}.{name}"
            else:
                full_name = name
            end = chunk_end(m.start())
            chunk_flat = re.sub(r"\s+", " ", stripped[m.start():end]).strip()
            is_stub = bool(STUB_RE.search(chunk_flat))
            last = full_name.rsplit(".", 1)[-1]
            open_named = last.startswith("open_")
            statement = statement_text(raw, stripped, m.start("kind"), end, kind)
            if is_stub and kind in ("theorem", "lemma", "def", "abbrev"):
                status = "stub"
            elif open_named and kind in ("def", "abbrev") and re.search(r":\s*Prop\b", statement):
                # A named open proposition: the statement itself is the entry.
                status = "open"
            elif kind in ("theorem", "lemma"):
                # An open_-named theorem with a real statement is proved;
                # the naming is recorded separately, not as its status.
                status = "proved"
            else:
                status = "definition"
            if status == "stub":
                provenance = "stub"
            elif status == "open":
                provenance = "conjecture/named open proposition"
            elif kind in ("theorem", "lemma"):
                provenance = "unclassified — audit pending"
            elif kind == "axiom":
                provenance = "unknown"
            else:
                provenance = "definition/construction"
            # Docstring immediately preceding, allowing attribute lines between.
            doc = None
            probe = line - 1
            while probe >= 1:
                text = lines[probe - 1].strip()
                if text.startswith("@["):
                    probe -= 1
                    continue
                break
            if probe in doc_by_end:
                doc = doc_by_end[probe][1]
            prev_line = ""
            for back in range(line - 2, -1, -1):
                if lines[back].strip():
                    prev_line = lines[back].strip()
                    break
            declarations.append({
                "name": full_name,
                "kind": kind,
                "module": module,
                "file": path,
                "line": line,
                "statement": statement,
                "docstring": doc,
                "explanation": doc,
                "status": status,
                "provenance_label": provenance,
                "namespace": namespace or None,
                "topic": topic_of(path),
                "authors": [],
                "aliases": [],
                "blueprint_refs": [],
                "citations": citation_hints((doc or "") + "\n" + raw[m.start():end]),
                "search_text": "",
                "dependencies": [],
                "_chunk": stripped[m.start():end],
                "_anonymous": anonymous,
                "_open_named": open_named,
                "_mods": (m.group("mods") or "").strip(),
                "_indented": bool(m.group("indent")),
                "_attribute_prefixed": "@[" in lines[line - 1].split(kind)[0],
                "_prev_line": prev_line,
            })

    sorries = []
    for token in ("sorry", "admit", "native_decide"):
        for m in re.finditer(r"\b" + token + r"\b", stripped):
            sorries.append({
                "token": token,
                "file": path,
                "line": stripped.count("\n", 0, m.start()) + 1,
            })
    authors, header_lines = file_authors(raw)
    for decl in declarations:
        decl["authors"] = authors
    notations = [
        {
            "kind": m.group(1),
            "line": stripped.count("\n", 0, m.start()) + 1,
            "text": m.group(0).strip(),
        }
        for m in NOTATION_RE.finditer(stripped)
    ]
    header_text = "\n".join(raw.split("\n")[:40])
    return {
        "module": module,
        "file": path,
        "imports": imports,
        "declarations": declarations,
        "examples": examples,
        "sorry_locations": sorries,
        "stripped": stripped,
        "authors": authors,
        "header_lines": header_lines,
        "notations": notations,
        "citations": citation_hints(header_text),
        "topic": topic_of(path),
    }


# ---------------------------------------------------------------------------
# The repository gate's counting rule, replicated exactly for validation.
# From scripts/check_stub_naming.py (DECL_START, NAME, STUB, declarations)
# and scripts/check_landing_claims.py (file_counts, tree_counts). The gate's
# strip_comments does not special-case strings; replicated as-is here.
# ---------------------------------------------------------------------------

GATE_DECL_START = re.compile(
    r"^(?:@\[|theorem|lemma|def|noncomputable|instance|structure|inductive|abbrev|example|"
    r"class|opaque|axiom)\b",
    re.M,
)
GATE_NAME = re.compile(r"^(?:theorem|lemma)\s+([A-Za-z_][A-Za-z0-9_'!?]*)")


def gate_strip_comments(src: str) -> str:
    out: list[str] = []
    i, depth, n = 0, 0, len(src)
    while i < n:
        if src.startswith("/-", i):
            depth += 1
            i += 2
            continue
        if src.startswith("-/", i) and depth:
            depth -= 1
            i += 2
            continue
        if depth:
            out.append("\n" if src[i] == "\n" else " ")
            i += 1
            continue
        if src.startswith("--", i):
            j = src.find("\n", i)
            if j < 0:
                break
            out.append(" " * (j - i))
            i = j
            continue
        out.append(src[i])
        i += 1
    return "".join(out)


def gate_file_counts(raw: str) -> dict:
    """(axioms, stubs, proved) exactly as check_landing_claims.file_counts."""
    src = gate_strip_comments(raw)
    axioms = len(re.findall(r"^axiom\s", src, re.M))
    stubs = proved = 0
    counted_lines: list[int] = []
    stub_lines: list[int] = []
    starts = [m.start() for m in GATE_DECL_START.finditer(src)] + [len(src)]
    for a, b in zip(starts, starts[1:]):
        chunk = src[a:b]
        m = GATE_NAME.match(chunk)
        if not m:
            continue
        line = src.count("\n", 0, a) + 1
        flat = re.sub(r"\s+", " ", chunk).strip()
        counted_lines.append(line)
        if STUB_RE.search(flat):
            stubs += 1
            stub_lines.append(line)
        else:
            proved += 1
    return {
        "axioms": axioms, "stubs": stubs, "proved": proved,
        "counted_lines": counted_lines, "stub_lines": stub_lines,
    }


def parse_published(texts: dict[str, str]) -> dict:
    """Numbers stated on the published surfaces at the pinned commit."""
    published: dict[str, dict] = {}

    def claim(text: str) -> dict:
        found = {}
        m = re.search(
            r"([\d,]+)\s+modules,\s*(?:>\s*)?([\d,]+)\s+(?:kernel-checked|proved)\s+theorems",
            text,
        )
        if m:
            found["modules"] = int(m.group(1).replace(",", ""))
            found["proved"] = int(m.group(2).replace(",", ""))
        m = re.search(r"([\d,]+)\s+sorries", text)
        if m:
            found["sorries"] = int(m.group(1).replace(",", ""))
        m = re.search(r"([\d,]+)\s+custom\s+axioms", text)
        if m:
            found["axioms"] = int(m.group(1).replace(",", ""))
        return found

    for path in ("README.md", "llms.txt", "CITATION.cff"):
        if path in texts:
            published[path] = claim(texts[path])
    if "index.html" in texts:
        html = texts["index.html"]
        stats = {}
        for num, label in re.findall(
            r'<span class="stat-num[^"]*"[^>]*>([\d,]+)</span>\s*'
            r'<span class="stat-label">([^<]+)</span>',
            html,
        ):
            stats[label.strip()] = int(num.replace(",", ""))
        entry = {}
        if "Lean Modules" in stats:
            entry["modules"] = stats["Lean Modules"]
        if "Open Stubs" in stats:
            entry["stubs"] = stats["Open Stubs"]
        if "Axioms" in stats:
            entry["axioms"] = stats["Axioms"]
        m = re.search(r'property="og:description" content="([^"]*)"', html)
        if m:
            og = m.group(1)
            ms = re.search(r"(\d+)\s+open stubs", og)
            if ms:
                entry["stubs_og"] = int(ms.group(1))
        published["index.html"] = entry
    if "blueprint/src/web.tex" in texts:
        m = re.search(
            r"There are currently \\textbf\{(\d+)\} such stubs\.",
            texts["blueprint/src/web.tex"],
        )
        if m:
            published["blueprint/src/web.tex"] = {"stubs": int(m.group(1))}
    return published


# ---------------------------------------------------------------------------
# Dependencies
# ---------------------------------------------------------------------------

TOKEN_RE = re.compile(IDENT + r"(?:\." + IDENT + r")*")


def resolve_dependencies(declarations: list[dict]) -> dict:
    full_names = {d["name"] for d in declarations}
    by_last: dict[str, set[str]] = defaultdict(set)
    for name in full_names:
        by_last[name.rsplit(".", 1)[-1]].add(name)
    ambiguous_tokens = 0
    ambiguous_examples: Counter = Counter()
    edges = 0
    for decl in declarations:
        deps: set[str] = set()
        for token in TOKEN_RE.findall(decl["_chunk"]):
            if token in full_names:
                if token != decl["name"]:
                    deps.add(token)
            elif "." not in token:
                candidates = by_last.get(token, set())
                if len(candidates) == 1:
                    target = next(iter(candidates))
                    if target != decl["name"]:
                        deps.add(target)
                elif len(candidates) > 1:
                    ambiguous_tokens += 1
                    ambiguous_examples[token] += 1
        decl["dependencies"] = sorted(deps)
        edges += len(deps)
    return {
        "dependency_edges": edges,
        "ambiguous_reference_tokens": ambiguous_tokens,
        "ambiguous_reference_examples": [
            {"name": name, "occurrences": count, "candidates": len(by_last[name])}
            for name, count in ambiguous_examples.most_common(20)
        ],
    }


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def module_name(path: str) -> str:
    return path[:-len(".lean")].replace("/", ".")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ref", default="main", help="branch or commit to extract (default: main)")
    parser.add_argument(
        "--offline", action="store_true",
        help="reuse cache/latest.json (pinned SHA + tree) and cached blobs; no API calls",
    )
    args = parser.parse_args()

    CACHE.mkdir(parents=True, exist_ok=True)
    DATA.mkdir(parents=True, exist_ok=True)
    manifest_file = CACHE / "latest.json"

    if args.offline:
        manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
        sha, entries = manifest["commit"], manifest["entries"]
        present = {e["path"] for e in entries}
        paths = {}
        for entry in entries:
            cached = cache_path(entry["sha"], entry["path"])
            if not cached.exists() or blob_sha(cached.read_bytes()) != entry["sha"]:
                raise SystemExit(f"offline cache miss or corrupt blob for {entry['path']}")
            paths[entry["path"]] = cached
        print(f"offline: pinned {sha}, {len(paths)} cached files")
    else:
        sha, tree = fetch_tree(args.ref)
        entries = wanted_entries(tree)
        present = {e["path"] for e in tree if e["type"] == "blob"}
        paths = ensure_cached(sha, entries)
        manifest_file.write_text(
            json.dumps({"commit": sha, "ref": args.ref, "entries": entries}, indent=1),
            encoding="utf-8",
        )
    print(f"pinned commit: {sha}")

    lean_paths = sorted(
        p for p in paths if p.startswith("GppVerify/") and p.endswith(".lean")
    )
    root_path = "GppVerify.lean" if "GppVerify.lean" in paths else None

    parsed_files: list[dict] = []
    gate_totals = Counter()
    gate_counted: set[tuple[str, int]] = set()
    gate_stub_lines: set[tuple[str, int]] = set()
    for path in lean_paths:
        raw = paths[path].read_text(encoding="utf-8")
        parsed_files.append(parse_file(path, module_name(path), raw))
        gate = gate_file_counts(raw)
        gate_totals.update({k: gate[k] for k in ("axioms", "stubs", "proved")})
        gate_counted.update((path, line) for line in gate["counted_lines"])
        gate_stub_lines.update((path, line) for line in gate["stub_lines"])

    root_parsed = None
    if root_path:
        raw_root = paths[root_path].read_text(encoding="utf-8")
        root_parsed = parse_file(root_path, "GppVerify", raw_root)

    all_parsed = parsed_files + ([root_parsed] if root_parsed else [])
    declarations = [d for f in all_parsed for d in f["declarations"]]
    dep_stats = resolve_dependencies(declarations)

    # --- aliases, blueprint refs, search text -------------------------------
    by_full_name: dict[str, list[dict]] = defaultdict(list)
    by_last_name: dict[str, list[dict]] = defaultdict(list)
    for d in declarations:
        by_full_name[d["name"]].append(d)
        by_last_name[d["name"].rsplit(".", 1)[-1]].append(d)

    def lookup(name: str) -> list[dict]:
        if name in by_full_name:
            return by_full_name[name]
        candidates = by_last_name.get(name.rsplit(".", 1)[-1], [])
        return candidates if len(candidates) == 1 else []

    alias_records = [d for d in declarations if d["kind"] == "alias"]
    for alias in alias_records:
        m = re.search(r":=\s*(" + IDENT + r"(?:\." + IDENT + r")*)", alias["_chunk"])
        if m:
            for target in lookup(m.group(1)):
                if alias["name"] not in target["aliases"]:
                    target["aliases"].append(alias["name"])

    blueprint_files = sorted(
        p for p in paths if p.startswith("blueprint/") and p.endswith(".tex")
    )
    blueprint_ref_total = 0
    blueprint_ref_matched = 0
    for bp_path in blueprint_files:
        bp_text = paths[bp_path].read_text(encoding="utf-8", errors="replace")
        labels = [
            (m.start(), m.group(1))
            for m in re.finditer(r"\\label\{([^}]+)\}", bp_text)
        ]
        for m in re.finditer(r"\\lean\{([^}]+)\}", bp_text):
            label = None
            for pos, lab in labels:
                if pos < m.start():
                    label = lab
                else:
                    break
            for ref_name in re.split(r"[,\s]+", m.group(1).strip()):
                if not ref_name:
                    continue
                blueprint_ref_total += 1
                targets = lookup(ref_name)
                if targets:
                    blueprint_ref_matched += 1
                for target in targets:
                    target["blueprint_refs"].append({
                        "file": bp_path,
                        "line": bp_text.count("\n", 0, m.start()) + 1,
                        "label": label,
                        "lean_name": ref_name,
                    })

    for d in declarations:
        parts = [
            d["name"], d["namespace"] or "", d["statement"],
            d["docstring"] or "", d["module"], d["topic"],
            " ".join(d["aliases"]),
            " ".join(c["text"] for c in d["citations"]),
            " ".join(d["authors"]),
        ]
        d["search_text"] = re.sub(r"\s+", " ", " ".join(parts)).strip()

    # --- counts -------------------------------------------------------------
    by_kind = Counter(d["kind"] for d in declarations)
    by_status = Counter(d["status"] for d in declarations)
    theorem_like = [d for d in declarations if d["kind"] in ("theorem", "lemma")]
    extracted_proved = sum(1 for d in theorem_like if d["status"] == "proved")
    extracted_open = sum(
        1 for d in theorem_like if d["_open_named"] and d["status"] != "stub"
    )
    extracted_stubs = sum(1 for d in theorem_like if d["status"] == "stub")
    axiom_decls = [d for d in declarations if d["kind"] == "axiom"]
    sorry_locations = [s for f in all_parsed for s in f["sorry_locations"]]
    sorry_counts = Counter(s["token"] for s in sorry_locations)

    # Reconcile extracted theorem/lemma set against the gate-counted set.
    extracted_lines = {(d["file"], d["line"]): d for d in theorem_like}
    only_extracted = [extracted_lines[k] for k in sorted(set(extracted_lines) - gate_counted)]
    only_gate = sorted(gate_counted - set(extracted_lines))
    extra_reasons = Counter()
    for d in only_extracted:
        if d["_attribute_prefixed"]:
            extra_reasons["attribute-prefixed on the declaration line (gate chunk starts with @[)"] += 1
        elif d["_mods"]:
            extra_reasons[f"modifier-prefixed ({d['_mods']})"] += 1
        elif d["_indented"]:
            extra_reasons["indented (gate requires column 0)"] += 1
        elif d["_prev_line"].startswith("@["):
            extra_reasons["attribute on preceding line (gate chunk starts with @[)"] += 1
        elif re.match(r"(?:omit|include)\b.*\bin$", d["_prev_line"]):
            extra_reasons["omit/include ... in on preceding line (gate chunk boundary missed)"] += 1
        elif not d["name"].rsplit(".", 1)[-1][0].isascii():
            extra_reasons["Unicode-initial name (gate name regex is ASCII-only)"] += 1
        else:
            extra_reasons["other (see samples)"] += 1
    stub_line_diff = {
        "extracted_stub_lines_not_gate_stub": [
            {"file": d["file"], "line": d["line"], "name": d["name"]}
            for d in theorem_like
            if d["status"] == "stub" and (d["file"], d["line"]) not in gate_stub_lines
        ],
        "gate_stub_lines_not_extracted_stub": [
            {"file": f, "line": line}
            for f, line in sorted(gate_stub_lines)
            if (f, line) not in extracted_lines
            or extracted_lines[(f, line)]["status"] != "stub"
        ],
    }

    texts = {
        p: paths[p].read_text(encoding="utf-8", errors="replace")
        for p in VALIDATION_PATHS
        if p in paths
    }
    published = parse_published(texts)
    gate_counts = {
        "modules": len(lean_paths),
        "proved": gate_totals["proved"],
        "stubs": gate_totals["stubs"],
        "axioms": gate_totals["axioms"],
    }
    validation = {}
    for surface, stated in published.items():
        checks = {}
        for key, value in stated.items():
            gate_key = "stubs" if key == "stubs_og" else key
            if gate_key in gate_counts:
                checks[key] = {
                    "stated": value,
                    "gate_rule_count": gate_counts[gate_key],
                    "match": value == gate_counts[gate_key],
                }
            elif key == "sorries":
                checks[key] = {
                    "stated": value,
                    "extracted_count": sorry_counts.get("sorry", 0),
                    "match": value == sorry_counts.get("sorry", 0),
                }
        validation[surface] = checks

    counts = {
        "repo": REPO,
        "pinned_commit": sha,
        "ref": args.ref,
        # Canon order: modules / proved / stubs / axioms.
        # Headline proved/stubs/axioms are the repository gate-rule counts,
        # the same rule behind every published surface; the broader
        # extraction counts follow and are reconciled below.
        "modules": gate_counts["modules"],
        "proved": gate_counts["proved"],
        "stubs": gate_counts["stubs"],
        "axioms": gate_counts["axioms"],
        "sorries": sorry_counts.get("sorry", 0),
        "admits": sorry_counts.get("admit", 0),
        "native_decide": sorry_counts.get("native_decide", 0),
        "modules_including_root": len(lean_paths) + (1 if root_path else 0),
        "root_module": "GppVerify" if root_path else None,
        "root_import_count": len(root_parsed["imports"]) if root_parsed else 0,
        "declarations_total": len(declarations),
        "declarations_by_kind": dict(sorted(by_kind.items())),
        "declarations_by_status": dict(sorted(by_status.items())),
        "examples_not_recorded": sum(f["examples"] for f in all_parsed),
        "extracted_theorem_lemma": {
            "total": len(theorem_like),
            "proved": extracted_proved,
            "stub": extracted_stubs,
            "open_named_not_stub_pattern": extracted_open,
        },
        "gate_rule_counts": gate_counts,
        "reconciliation_extracted_vs_gate": {
            "theorem_lemma_only_in_extraction": len(only_extracted),
            "theorem_lemma_only_in_gate": len(only_gate),
            "extra_extraction_reasons": dict(extra_reasons),
            "extra_extraction_samples": [
                {"file": d["file"], "line": d["line"], "name": d["name"], "status": d["status"]}
                for d in only_extracted[:20]
            ],
            "gate_only_samples": [
                {"file": f, "line": line} for f, line in only_gate[:20]
            ],
            **stub_line_diff,
        },
        "axiom_locations": [
            {"name": d["name"], "file": d["file"], "line": d["line"]}
            for d in axiom_decls
        ],
        "sorry_locations": sorry_locations,
        "dependency_edges": dep_stats["dependency_edges"],
        "ambiguous_reference_tokens": dep_stats["ambiguous_reference_tokens"],
        "ambiguous_reference_examples": dep_stats["ambiguous_reference_examples"],
        "provenance_label_counts": dict(sorted(Counter(
            d["provenance_label"] for d in declarations
        ).items())),
        "explanation_coverage": {
            "with_docstring": sum(1 for d in declarations if d["explanation"]),
            "without_docstring": sum(1 for d in declarations if not d["explanation"]),
        },
        "authors_coverage": {
            "declarations_with_file_authors": sum(1 for d in declarations if d["authors"]),
            "modules_with_authors": sum(1 for f in parsed_files if f["authors"]),
            "distinct_authors": sorted({a for f in parsed_files for a in f["authors"]}),
        },
        "citation_hints": {
            "declarations_with_citations": sum(1 for d in declarations if d["citations"]),
            "total_hints": sum(len(d["citations"]) for d in declarations),
            "by_type": dict(sorted(Counter(
                c["type"] for d in declarations for c in d["citations"]
            ).items())),
        },
        "aliases": {
            "alias_declarations": len(alias_records),
            "declarations_with_aliases": sum(1 for d in declarations if d["aliases"]),
            "notation_declarations": sum(len(f["notations"]) for f in all_parsed),
        },
        "blueprint": {
            "tex_files": len(blueprint_files),
            "lean_refs": blueprint_ref_total,
            "lean_refs_matched_to_declaration": blueprint_ref_matched,
            "declarations_with_blueprint_refs": sum(
                1 for d in declarations if d["blueprint_refs"]
            ),
        },
        "status_json_in_tree": any(p.endswith("status.json") for p in present),
        "validation_files_present": sorted(texts),
        "published_counts_stated": published,
        "published_validation": validation,
    }

    # --- modules ------------------------------------------------------------
    modules = []
    for f in all_parsed:
        decls = f["declarations"]
        modules.append({
            "module": f["module"],
            "file": f["file"],
            "imports": f["imports"],
            "declaration_count": len(decls),
            "proved_count": sum(1 for d in decls if d["status"] == "proved"),
            "stub_count": sum(1 for d in decls if d["status"] == "stub"),
            "open_count": sum(1 for d in decls if d["status"] == "open"),
            "definition_count": sum(1 for d in decls if d["status"] == "definition"),
            "axiom_count": sum(1 for d in decls if d["kind"] == "axiom"),
            "sorry_count": sum(1 for s in f["sorry_locations"] if s["token"] == "sorry"),
            "topic": f["topic"],
            "authors": f["authors"],
            "header_lines": f["header_lines"],
            "notations": f["notations"],
            "citations": f["citations"],
            "root": f["file"] == root_path,
        })
    modules.sort(key=lambda m: m["module"])

    # --- graph --------------------------------------------------------------
    internal_modules = {m["module"] for m in modules}
    nodes: list[dict] = []
    edges: list[dict] = []
    external_modules: set[str] = set()
    for m in modules:
        nodes.append({
            "id": f"module:{m['module']}", "type": "module",
            "label": m["module"], "file": m["file"], "external": False,
        })
        for imp in m["imports"]:
            if imp not in internal_modules:
                external_modules.add(imp)
            edges.append({
                "source": f"module:{m['module']}",
                "target": f"module:{imp}",
                "type": "import",
            })
    for imp in sorted(external_modules):
        nodes.append({
            "id": f"module:{imp}", "type": "module",
            "label": imp, "file": None, "external": True,
        })
    name_counts = Counter(d["name"] for d in declarations)
    decl_id = {}
    for d in declarations:
        node_id = f"decl:{d['name']}"
        if name_counts[d["name"]] > 1:
            node_id = f"decl:{d['name']}@{d['module']}:{d['line']}"
        decl_id[id(d)] = node_id
        nodes.append({
            "id": node_id, "type": "declaration", "label": d["name"],
            "kind": d["kind"], "status": d["status"], "module": d["module"],
            "topic": d["topic"], "provenance_label": d["provenance_label"],
        })
    name_to_id = {}
    for d in declarations:
        name_to_id.setdefault(d["name"], decl_id[id(d)])
    for d in declarations:
        for dep in d["dependencies"]:
            edges.append({
                "source": decl_id[id(d)],
                "target": name_to_id[dep],
                "type": "dependency",
            })
    counts["import_edges"] = sum(1 for e in edges if e["type"] == "import")
    counts["external_modules_referenced"] = len(external_modules)
    counts["duplicate_declaration_names"] = sum(
        1 for _name, c in name_counts.items() if c > 1
    )
    graph = {"pinned_commit": sha, "nodes": nodes, "edges": edges}

    # --- write outputs --------------------------------------------------------
    public_declarations = [
        {k: d[k] for k in (
            "name", "kind", "module", "file", "line",
            "statement", "docstring", "explanation", "status",
            "provenance_label", "namespace", "topic", "authors",
            "aliases", "blueprint_refs", "citations", "search_text",
            "dependencies",
        )}
        for d in declarations
    ]
    public_declarations.sort(key=lambda d: (d["module"], d["line"]))
    outputs = {
        "declarations.json": public_declarations,
        "modules.json": modules,
        "counts.json": counts,
        "graph.json": graph,
    }
    for filename, payload in outputs.items():
        dest = DATA / filename
        dest.write_text(
            json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
            encoding="utf-8",
        )
        print(f"wrote {dest} ({dest.stat().st_size} bytes)")

    print(
        f"counts: {counts['modules']} modules / {counts['proved']} proved / "
        f"{counts['stubs']} stubs / {counts['axioms']} axioms / "
        f"{counts['sorries']} sorries (gate rule)"
    )
    print(
        f"extracted: {len(declarations)} declarations, "
        f"{len(theorem_like)} theorem/lemma "
        f"({extracted_proved} proved, {extracted_stubs} stub, {extracted_open} open-named)"
    )
    for surface, checks in validation.items():
        for key, check in checks.items():
            state = "MATCH" if check["match"] else "MISMATCH"
            print(f"validation {surface} {key}: stated {check['stated']} -> {state}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
