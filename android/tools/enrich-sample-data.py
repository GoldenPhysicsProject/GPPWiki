#!/usr/bin/env python3
"""Add provenance / aliases / authors / citations to the bundled SAMPLE data.

The bundled entries under app/src/main/assets/data/ are illustrative sample
data (see README.md). This script stamps each sample entry with realistic
sample values for the newer contract fields — aliases, authors, citations,
provenance_label, provenance_note, what_it_is, what_it_does, search_text —
so search, filters, and article pages can be demonstrated offline. Real
generated data carries these fields from the data lanes; this script
refuses to run once real data has been synced in (it checks the sample
markers first), and it is idempotent on the sample.

Labelling discipline, as on the web sample: GPP-native-novel only where
canon facts support it (the identification-implies-RH implication and the
fixed-locus principle), classical-transcribed for Haar/Schur, two entries
left unclassified-audit-pending on purpose, and no numerical-evidence or
external-imported sample faked here (the external-imported Alpöge example
is the web sample's zeros-on-the-line entry; here Alpöge appears as a
citation on the implication entry). Sample values are labelled sample in
every provenance note.
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ENTRIES = ROOT / "app/src/main/assets/data/entries.json"
COVERAGE = ROOT / "app/src/main/assets/data/coverage.json"

PROVENANCE_TEXT = {
    "gpp-native-novel": "GPP-native novel result",
    "gpp-formalization-known": "GPP formalization of a known result",
    "external-imported": "Imported from external work",
    "classical-transcribed": "Classical result, transcribed",
    "definition-construction": "Definition / construction",
    "falsifier-nogo": "Falsifier / no-go result",
    "conjecture-open": "Conjecture / open obligation",
    "stub": "Stub",
    "numerical-evidence": "Numerical evidence",
    "unclassified-audit-pending": "Unclassified — audit pending",
}

GPP_PAPER = {"authors": ["Daniel Toupin"], "year": 2026,
             "title": "s = Δ: The Riemann CFT",
             "url": "https://goldenphysics.org",
             "relation": "GPP preprint (sample citation)"}
ALPOGE = {"authors": ["Levent Alpöge"], "year": 2026,
          "title": "Proof of the Riemann hypothesis statement",
          "relation": "external result imported by GPP (sample citation; "
                      "full reference supplied by the data lane)"}
RIEMANN = {"authors": ["Bernhard Riemann"], "year": 1859,
           "title": "Über die Anzahl der Primzahlen unter einer gegebenen Größe",
           "relation": "classical source"}
TATE = {"authors": ["John Tate"], "year": 1950,
        "title": "Fourier Analysis in Number Fields and Hecke's Zeta-Functions",
        "relation": "classical source (Princeton dissertation)"}
HAAR = {"authors": ["Alfréd Haar"], "year": 1933,
        "title": "Der Maßbegriff in der Theorie der kontinuierlichen Gruppen",
        "relation": "classical source"}
SCHUR = {"authors": ["Issai Schur"], "year": 1905,
         "title": "Neue Begründung der Theorie der Gruppencharaktere",
         "relation": "classical source"}
VIRASORO = {"authors": ["Miguel Virasoro"], "year": 1970,
            "title": "Subsidiary conditions and ghosts in dual-resonance models",
            "doi": "10.1103/PhysRevD.1.2933", "relation": "classical source"}
FEIGIN_FUKS = {"authors": ["Boris Feigin", "Dmitry Fuks"], "year": 1984,
               "title": "Representations of the Virasoro algebra",
               "relation": "classical theorem formalized (sample citation)"}
DANIEL = ["Daniel Toupin"]

# slug -> (provenance_label, provenance_note, aliases, authors, citations,
#          what_it_is, what_it_does)
META = {
 "shadow-involution": ("definition-construction",
   "Sample. GPP's defining map Δ ↦ d − Δ; the shadow transform itself is classical CFT data.",
   ["shadow map", "Δ ↦ d − Δ", "shadow transform"], DANIEL, [GPP_PAPER],
   "The map sending a conformal weight Δ to its shadow d − Δ.",
   "It is the involution whose fixed line at d = 1 is the critical line Re s = 1/2."),
 "shadow-involution-involutive": ("gpp-formalization-known",
   "Sample. Immediate from the definition; formalized in GPPVerify.",
   ["involutive", "applying shadow twice"], DANIEL, [], "", ""),
 "shadow-fixed-line": ("gpp-formalization-known",
   "Sample. Elementary fixed-locus computation, formalized in GPPVerify.",
   ["fixed locus", "Re Δ = d/2", "critical line"], DANIEL, [GPP_PAPER], "", ""),
 "disk-coordinate": ("definition-construction",
   "Sample. GPP's disk reading of the critical line; the Möbius coordinate itself is classical.",
   ["w = s/(1−s)", "Möbius coordinate", "disk coordinate"], DANIEL, [GPP_PAPER],
   "The coordinate w = s/(1−s), which sends the critical line to the unit circle.",
   "In this coordinate the shadow map reads w ↦ 1/w, so interior and exterior are the two parity copies."),
 "disk-shadow-inversion": ("gpp-formalization-known",
   "Sample. Elementary Möbius computation, formalized in GPPVerify.",
   ["shadow as inversion", "w ↦ 1/w", "inversion in the unit circle"], DANIEL,
   [GPP_PAPER], "", ""),
 "critical-line-unit-circle": ("gpp-formalization-known",
   "Sample. The modulus computation is elementary; its reading as the critical line is GPP's.",
   ["unit circle", "‖w‖ = 1", "critical line as circle"], DANIEL, [GPP_PAPER],
   "The disk coordinate has modulus one exactly on the critical line.",
   "It turns the fixed line into a circle, the form in which unitarity forces the zeros onto it."),
 "half-density": ("definition-construction",
   "Sample. The half-density construction as defined in GPPVerify.",
   ["half-densities", "square root of a measure"], DANIEL, [GPP_PAPER], "", ""),
 "half-density-pairing": ("definition-construction",
   "Sample. The pairing construction; each factor carries half the measure.",
   ["half-density pairing", "measure-independent pairing"], DANIEL, [GPP_PAPER], "", ""),
 "reference-measure-covariance": ("gpp-formalization-known",
   "Sample. Covariance of the pairing under a change of reference measure, formalized in GPPVerify.",
   ["reference measure", "covariance", "half-density framing"], DANIEL, [GPP_PAPER],
   "Changing the reference measure and rescaling representatives leaves the pairing unchanged.",
   "It is what makes the half-density framing canonical, and the cheapest test of the quotient framing."),
 "e-corr": ("definition-construction",
   "Sample. GPP's sewing correction factor; its sewing definition is the central open construction, so status is open while the entry is a definition.",
   ["e_corr", "sewing correction", "correction factor"], DANIEL, [GPP_PAPER],
   "The correction factor comparing the d = 1 theory's two-point function with the arithmetic one.",
   "Its operator weight is where the selecting data must come from; constant weight is refuted."),
 "e-corr-sewing-identity": ("conjecture-open",
   "Sample open obligation: to be derived rather than adjoined.",
   ["sewing identity", "e_corr symmetry"], DANIEL, [GPP_PAPER],
   "The sewing identity: e_corr is invariant under the shadow map.",
   "Together with the identification s = Δ it places the zeros on the fixed line; the must in s = Δ lives here."),
 "sewing-adjunction-independence": ("falsifier-nogo",
   "Sample. Canon-supported no-go: the three adjoined items are independent of the d = 1 package as constituted, with explicit countermodels.",
   ["independence of adjoined data", "sewing adjunction", "countermodels"], DANIEL,
   [GPP_PAPER], "", ""),
 "finite-place-characters": ("stub",
   "Sample stub. Finite-place unitary characters are part of the Tate-functional data adjoined to the package.",
   ["finite places", "unitary characters"], DANIEL, [TATE], "", ""),
 "tate-functional": ("stub",
   "Sample stub. The local zeta integral of Tate's thesis, in stub form.",
   ["Tate functional", "local zeta integral"], ["John Tate"], [TATE],
   "The local zeta integral pairing a Schwartz function with a unitary character at a place.",
   "Factorised over places, Tate functionals are the local data the sewing identity must assemble."),
 "archimedean-character": ("gpp-formalization-known",
   "Sample. The archimedean character, trivial on positive reals in the package normalisation, formalized in GPPVerify.",
   ["archimedean place", "trivial on positive reals"], DANIEL, [TATE], "", ""),
 "global-compatibility": ("conjecture-open",
   "Sample open obligation: compatibility of local data across places, to derive rather than adjoin; shown independent of the present package.",
   ["global compatibility", "product formula compatibility"], DANIEL,
   [TATE, GPP_PAPER], "", ""),
 "virasoro-algebra": ("definition-construction",
   "Sample. The Virasoro algebra as central extension of Witt, as constructed in GPPVerify; central-charge convention stated with any value.",
   ["Virasoro algebra", "central extension", "central charge"], ["Miguel Virasoro"],
   [VIRASORO], "", ""),
 "fock-space": ("definition-construction",
   "Sample. The highest-weight Fock module of the free boson, as constructed in GPPVerify.",
   ["Fock space", "free boson", "highest-weight module"], DANIEL, [GPP_PAPER], "", ""),
 "feigin-fuks": ("gpp-formalization-known",
   "Sample. The Feigin–Fuks theorem, formalized in GPPVerify; the theorem itself is classical.",
   ["Feigin–Fuks", "free-field realisation", "Verma modules"],
   ["Boris Feigin", "Dmitry Fuks"], [FEIGIN_FUKS],
   "Verma-type modules of the Virasoro algebra realised by free-field Fock spaces.",
   "It supplies the representation theory the Witt/Virasoro machinery stands on."),
 "haar-measure-circle": ("classical-transcribed",
   "Sample. Classical Haar measure on the circle group, transcribed for the disk-coordinate picture.",
   ["Haar measure", "invariant measure", "circle group"], ["Alfréd Haar"], [HAAR],
   "Normalised Haar measure on the circle group.",
   "It is the reference measure for the disk-coordinate picture of the critical line."),
 "schur-orthogonality": ("classical-transcribed",
   "Sample. Classical Schur orthogonality, transcribed for the sewing computations.",
   ["Schur orthogonality", "characters orthogonal"], ["Issai Schur"], [SCHUR], "", ""),
 "prime-screening-onset": ("stub",
   "Sample stub. The onset scale, past log 2 where the primes enter, is still to be located.",
   ["prime screening", "screening onset", "log 2"], DANIEL, [GPP_PAPER], "", ""),
 "decimation-operator": ("definition-construction",
   "Sample. The decimation operator construction, the finite shadow of prime screening.",
   ["decimation", "decimation operators"], DANIEL, [GPP_PAPER], "", ""),
 "shadow-iso": ("conjecture-open",
   "Sample open proposition. The identity s = Δ is not conditional; the current derivation/package is incomplete.",
   ["s = Δ", "ShadowIso", "the identification"], DANIEL, [GPP_PAPER],
   "The identification of Riemann's s with the conformal weight Δ of the d = 1 theory.",
   "Once built, it reads the zeros' location off the fixed line of the shadow involution."),
 "identification-implies-rh": ("gpp-native-novel",
   "Sample. Canon-supported: the implication from the identification to Mathlib's RiemannHypothesis is merged in GPPVerify (PR #749). The statement itself is proved externally by Alpöge and imported.",
   ["identification implies RH", "ShadowIso implies RiemannHypothesis"], DANIEL,
   [GPP_PAPER, ALPOGE, RIEMANN],
   "The implication from the s = Δ identification to Mathlib's RiemannHypothesis statement.",
   "It is the bridge that turns the identification, once built, into the zeros-on-the-line statement."),
 "zero-orbitals": ("stub",
   "Sample stub. Zero orbitals are under construction.",
   ["zero orbitals", "zeros as highest-weight vectors"], DANIEL, [GPP_PAPER], "", ""),
 "f-theta-control": ("definition-construction",
   "Sample. GPP's shifted control datum F_θ, defined to separate self-dual data from shifted controls.",
   ["F_θ", "F theta", "shifted control", "control datum"], DANIEL, [GPP_PAPER],
   "F_θ, the standing non-self-dual control.",
   "Any principle-grade argument must separate ζ from F_θ; discriminating power lives in the carrier, not the rates."),
 "fixed-locus-principle": ("gpp-native-novel",
   "Sample. Daniel's fixed-locus principle (2026-11-23): positivity lives at the fixed locus of the involution, for exactly the self-dual data.",
   ["fixed-locus principle", "positivity at the fixed locus", "self-dual data"],
   DANIEL, [GPP_PAPER],
   "Positivity lives at the fixed locus of the involution, for exactly the self-dual data.",
   "It is the organising test across the metaproblems: an argument counts only if it separates the self-dual datum from its shifted controls."),
 "toeplitz-hyperplane": ("unclassified-audit-pending",
   "Sample. Provenance not yet audited; the entry must not read as finished until the audit records where the criterion comes from.",
   ["Toeplitz hyperplane", "Toeplitz form"], DANIEL, [], "", ""),
 "krein-bridge": ("unclassified-audit-pending",
   "Sample. Provenance not yet audited; the entry must not read as finished until the audit records where the equivalence comes from.",
   ["Krein bridge", "Krein space"], DANIEL, [], "", ""),
}


def main() -> int:
    coverage = json.loads(COVERAGE.read_text()) if COVERAGE.exists() else {}
    entries = json.loads(ENTRIES.read_text())
    if isinstance(entries, dict):
        entries = entries.get("entries", [])
    is_sample = coverage.get("generated_from") == "sample" or any(
        e.get("entry_state") == "sample" for e in entries)
    if not is_sample:
        print("refusing: bundled data is not marked sample; real data "
              "carries these fields from the data lanes", file=sys.stderr)
        return 2
    missing = [e["slug"] for e in entries if e["slug"] not in META]
    if missing:
        print(f"refusing: no sample metadata for {missing}", file=sys.stderr)
        return 2
    for e in entries:
        label, note, aliases, authors, citations, what, does = META[e["slug"]]
        e["aliases"] = aliases
        e["authors"] = authors
        e["citations"] = citations
        e["provenance_label"] = label
        e["provenance_note"] = note
        e["what_it_is"] = what
        e["what_it_does"] = does
        e["search_text"] = " ".join([
            e.get("title", ""), e.get("name", ""), e["slug"],
            e.get("kind", ""), e.get("module", ""), e.get("topic", ""),
            e.get("status", ""), label, PROVENANCE_TEXT[label], note,
            " ".join(aliases), " ".join(authors), e.get("docstring", ""),
            e.get("statement", ""), what, does,
            " ".join(" ".join([", ".join(c.get("authors", [])),
                               str(c.get("year", "")), c.get("title", ""),
                               c.get("arxiv", ""), c.get("doi", ""),
                               c.get("url", ""), c.get("relation", "")])
                     for c in citations),
        ])
    ENTRIES.write_text(json.dumps(entries, indent=2, ensure_ascii=False) + "\n")
    counts = {label: sum(1 for e in entries
                          if e["provenance_label"] == label)
              for label in PROVENANCE_TEXT}
    print(f"sample entries enriched: {len(entries)}")
    print(f"provenance (sample): {counts}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
