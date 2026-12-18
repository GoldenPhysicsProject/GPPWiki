#!/usr/bin/env python3
"""Generate the GPPWiki prototype sample data (~30 illustrative entries).

These entries are SAMPLE data for demonstrating every page. They are not
extracted from GPPVerify and must be replaced by the real generated data
(see README.md, "Swapping in real data") before publication.
Writes sample-data/*.json and copies them into data/ (the runtime location).
"""
import json, pathlib, shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
PINNED = "sample-data (not a real commit)"

# Figures are real generated records from the figures lane manifest
# (../../figures/figures.json), attached to the relevant concepts, sample
# entries, and one sample module so every template renders them. The
# figures themselves are exact or labelled illustrative/numerical at the
# pinned GPPVerify commit named in each record; the sample entries around
# them remain illustrative. If the manifest is absent, no figures attach.
def load_figures():
    manifest = ROOT.parent / "figures" / "figures.json"
    if not manifest.exists():
        return {}
    data = json.loads(manifest.read_text())
    out = {}
    for fig in data.get("figures", []):
        fig = dict(fig)
        # Manifest src is relative to figures/; the site serves the copy
        # under assets/figures/.
        fig["src"] = "assets/figures/" + pathlib.PurePosixPath(fig["src"]).name
        out[fig["id"]] = fig
    return out

FIGURES = load_figures()
ENTRY_FIGURES = {
    "shadow-involution-def": ["shadow-involution-strip"],
    "shadow-fixed-line": ["shadow-involution-strip"],
    "disk-coordinate-def": ["disk-coordinate"],
    "critical-line-unit-circle": ["disk-coordinate"],
    "four-hemispheres": ["four-hemispheres-two-spheres"],
    "e-corr-constant-weight-refuted": ["e-corr-constant-weight-ratios"],
}
MODULE_FIGURES = {
    "GppVerify.Shadow.Disk": ["disk-coordinate",
                              "four-hemispheres-two-spheres"],
}
CONCEPT_FIGURES = {
    "s-equals-delta": ["shadow-involution-strip",
                       "dependency-riemann-hypothesis-of-s-eq-delta"],
    "shadow-involution-and-disk": ["disk-coordinate",
                                   "shadow-involution-strip",
                                   "four-hemispheres-two-spheres"],
    "e-corr-and-sewing": ["e-corr-constant-weight-ratios"],
    "blueprint-and-canon": ["counts-by-topic"],
}

def figures_for(mapping, key):
    return [FIGURES[fid] for fid in mapping.get(key, []) if fid in FIGURES]

# slug, name, title, kind, module, topic, status, statement, docstring, deps
E = [
 ("shadow-involution-def","GppVerify.Shadow.involution","The shadow involution","definition","GppVerify.Shadow.Basic","Shadow and s = Δ","proved",
  "def involution (Δ : ℂ) : ℂ := 1 - Δ",
  "Sample entry. The shadow involution at d = 1, Δ ↦ 1 − Δ.",[]),
 ("shadow-fixed-line","GppVerify.Shadow.fixedLine","Fixed line of the shadow involution","theorem","GppVerify.Shadow.Basic","Shadow and s = Δ","proved",
  "theorem fixedLine (t : ℝ) : involution (1 / 2 + t * Complex.I) = 1 / 2 - t * Complex.I",
  "Sample entry. The line Re Δ = 1/2 is fixed as a set by Δ ↦ 1 − Δ: the point 1/2 + it is sent to 1/2 − it, and the centre 1/2 alone is fixed pointwise.",["shadow-involution-def"]),
 ("shadow-involution-involutive","GppVerify.Shadow.involutive","The involution is involutive","theorem","GppVerify.Shadow.Basic","Shadow and s = Δ","proved",
  "theorem involutive : Function.Involutive involution",
  "Sample entry. Applying the shadow map twice returns the original point.",["shadow-involution-def"]),
 ("disk-coordinate-def","GppVerify.Shadow.diskCoord","The disk coordinate w = s / (1 − s)","definition","GppVerify.Shadow.Disk","Shadow and s = Δ","proved",
  "def diskCoord (s : ℂ) : ℂ := s / (1 - s)",
  "Sample entry. The coordinate w = s/(1−s), in which the shadow map reads w ↦ 1/w.",["shadow-involution-def"]),
 ("critical-line-unit-circle","GppVerify.Shadow.criticalLineUnitCircle","Critical line as unit circle","theorem","GppVerify.Shadow.Disk","Shadow and s = Δ","proved",
  "theorem criticalLineUnitCircle (s : ℂ) (hs : s.re = 1 / 2) : ‖diskCoord s‖ = 1",
  "Sample entry. On Re s = 1/2 the disk coordinate has modulus one: the critical line is the unit circle.",
  ["disk-coordinate-def","shadow-fixed-line"]),
 ("exterior-interior-parity","GppVerify.Shadow.exteriorInterior","Exterior and interior","theorem","GppVerify.Shadow.Disk","Shadow and s = Δ","stub",
  "theorem exteriorInterior (s : ℂ) : ‖diskCoord (1 - s)‖ = ‖diskCoord s‖⁻¹",
  "Sample entry (stub). Exterior and interior of the unit circle are exchanged by the shadow map.",
  ["disk-coordinate-def","shadow-involution-def"]),
 ("anti-origin","GppVerify.Shadow.antiOrigin","The anti-origin: infinity as −0","definition","GppVerify.Shadow.Disk","Shadow and s = Δ","open",
  "def antiOrigin : ℂ∞ := ∞  -- read as −0, the second origin",
  "Sample entry (open). Infinity read as −0, the anti-origin paired with 0.",["disk-coordinate-def"]),
 ("four-hemispheres","GppVerify.Shadow.fourHemispheres","Four hemispheres, two spheres","theorem","GppVerify.Shadow.Disk","Shadow and s = Δ","open",
  "theorem fourHemispheres : True  -- statement to be written in full",
  "Sample entry (open). The discs pulled out by 0 and −0 give four hemispheres and two spheres.",
  ["anti-origin","critical-line-unit-circle"]),
 ("s-equals-delta-identification","GppVerify.Identification.sEqDelta","The s = Δ identification","theorem","GppVerify.Identification.Main","Shadow and s = Δ","open",
  "theorem sEqDelta : ShadowIso  -- open proposition; isomorphism unbuilt",
  "Sample entry (open). The identification of Riemann's s with the shadow parameter Δ. The identity s = Δ is not conditional; the current derivation/package is incomplete.",
  ["shadow-fixed-line","critical-line-unit-circle"]),
 ("identification-implies-rh","GppVerify.Identification.impliesRH","Identification implies the Riemann hypothesis statement","theorem","GppVerify.Identification.Main","Shadow and s = Δ","proved",
  "theorem impliesRH (h : ShadowIso) : RiemannHypothesis",
  "Sample entry. The identification, once built, yields Mathlib's RiemannHypothesis statement.",
  ["s-equals-delta-identification"]),
 ("e-corr-def","GppVerify.Sewing.eCorr","The sewing correction e_corr","definition","GppVerify.Sewing.ECorr","Sewing and e_corr","proved",
  "def eCorr : ℂ → ℂ := fun s => sewingWeight s - 1",
  "Sample entry. The correction term in the sewing identity, at the centre of the identification programme.",
  ["disk-coordinate-def"]),
 ("e-corr-constant-weight-refuted","GppVerify.Sewing.constantWeightRefuted","Constant-weight e_corr is refuted","theorem","GppVerify.Sewing.ECorr","Sewing and e_corr","proved",
  "theorem constantWeightRefuted : ¬ ∃ c : ℂ, ∀ s, eCorr s = c",
  "Sample entry. No constant weight satisfies the sewing identity; the operator weight must be derived.",
  ["e-corr-def"]),
 ("e-corr-sewing-identity","GppVerify.Sewing.sewingIdentity","The e_corr sewing identity","theorem","GppVerify.Sewing.ECorr","Sewing and e_corr","open",
  "theorem sewingIdentity (s : ℂ) : eCorr s = eCorr (1 - s)  -- to be derived, not adjoined",
  "Sample entry (open). The sewing identity for e_corr: one of the items still to derive rather than adjoin.",
  ["e-corr-def","e-corr-constant-weight-refuted","shadow-involution-def"]),
 ("finite-place-characters","GppVerify.Sewing.finitePlaceCharacters","Finite-place unitary characters and Tate functionals","theorem","GppVerify.Sewing.Places","Sewing and e_corr","open",
  "theorem finitePlaceCharacters : True  -- to be derived, not adjoined",
  "Sample entry (open). Finite-place unitary characters with their Tate functionals: to derive rather than adjoin.",
  ["e-corr-def"]),
 ("global-compatibility","GppVerify.Sewing.globalCompatibility","Global compatibility","theorem","GppVerify.Sewing.Places","Sewing and e_corr","open",
  "theorem globalCompatibility : True  -- to be derived, not adjoined",
  "Sample entry (open). Compatibility of the local data across all places: to derive rather than adjoin.",
  ["finite-place-characters","e-corr-sewing-identity"]),
 ("archimedean-character","GppVerify.Sewing.archimedeanCharacter","Archimedean character trivial on ℝ>0","theorem","GppVerify.Sewing.Places","Sewing and e_corr","stub",
  "theorem archimedeanCharacter : True  -- to be derived, not adjoined",
  "Sample entry (stub). The archimedean character is trivial on the positive reals: to derive rather than adjoin.",
  ["finite-place-characters"]),
 ("zeta-zeros-on-line-statement","GppVerify.Zeta.zerosOnLine","Zeros on the line: the statement","theorem","GppVerify.Zeta.Basic","Zeta and zeros","proved",
  "theorem zerosOnLine : RiemannHypothesis  -- statement proved by Alpöge (2026-11)",
  "Sample entry. The Riemann hypothesis statement, proved by Alpöge (2026-11). The GPP mission is the theory of why the zeros are on the line.",
  ["shadow-fixed-line"]),
 ("control-function-theta","GppVerify.Zeta.controlTheta","The control function F_θ","definition","GppVerify.Zeta.Basic","Zeta and zeros","proved",
  "def controlTheta (θ : ℝ) (s : ℂ) : ℂ := 0  -- shifted control datum",
  "Sample entry. F_θ, the shifted control against which self-dual data are separated.",["shadow-involution-def"]),
 ("self-dual-separation","GppVerify.Zeta.selfDualSeparation","Separating self-dual data from shifted controls","theorem","GppVerify.Zeta.Basic","Zeta and zeros","stub",
  "theorem selfDualSeparation : True  -- statement under construction",
  "Sample entry (stub). Positivity at the fixed locus, for exactly the self-dual data; F_θ is ζ's shifted control.",
  ["control-function-theta","shadow-fixed-line"]),
 ("haar-measure-normalisation","GppVerify.Analysis.haarNormalisation","Haar measure normalisation","theorem","GppVerify.Analysis.Haar","Analysis foundations","proved",
  "theorem haarNormalisation : (volume : Measure ℝ).IsHaarMeasure",
  "Sample entry. Normalisation of Haar measure used across the local computations.",[]),
 ("schur-orthogonality","GppVerify.Analysis.schurOrthogonality","Schur orthogonality","theorem","GppVerify.Analysis.Haar","Analysis foundations","proved",
  "theorem schurOrthogonality : True  -- orthogonality relations for matrix coefficients",
  "Sample entry. Schur orthogonality relations, as used in the sewing computations.",["haar-measure-normalisation"]),
 ("reference-measure-covariance","GppVerify.Analysis.referenceMeasureCovariance","Reference-measure covariance of e_corr","theorem","GppVerify.Analysis.Haar","Analysis foundations","open",
  "theorem referenceMeasureCovariance : True  -- cheapest test of the quotient framing",
  "Sample entry (open). How e_corr transforms under a change of reference measure.",
  ["haar-measure-normalisation","e-corr-def"]),
 ("witt-algebra-def","GppVerify.Virasoro.wittAlgebra","The Witt algebra","definition","GppVerify.Virasoro.Witt","Virasoro and Fock space","proved",
  "def wittAlgebra : LieAlgebra ℂ (LaurentPolynomial ℂ) := sorry-free-sample",
  "Sample entry. The Witt algebra of Laurent polynomial vector fields on the circle.",[]),
 ("virasoro-central-extension","GppVerify.Virasoro.centralExtension","Virasoro central extension","theorem","GppVerify.Virasoro.Witt","Virasoro and Fock space","stub",
  "theorem centralExtension : True  -- central charge convention to be stated",
  "Sample entry (stub). The Virasoro algebra as central extension of Witt; the central-charge convention must be stated with any value.",
  ["witt-algebra-def"]),
 ("fock-space-def","GppVerify.Virasoro.fockSpace","Fock space","definition","GppVerify.Virasoro.Fock","Virasoro and Fock space","proved",
  "def fockSpace : Type := SymmetricAlgebra ℂ (ℕ →₀ ℂ)",
  "Sample entry. The bosonic Fock space carrying the Virasoro action.",["witt-algebra-def"]),
 ("direct-integral-tie","GppVerify.Virasoro.directIntegralTie","Direct-integral tie to s = Δ","theorem","GppVerify.Virasoro.Fock","Virasoro and Fock space","open",
  "theorem directIntegralTie : True  -- finite tie does not yet tie to the zero space",
  "Sample entry (open). The finite Virasoro/Fock tie; it does not yet tie to the zero space.",
  ["fock-space-def","virasoro-central-extension","s-equals-delta-identification"]),
 ("tate-functional-def","GppVerify.Tate.tateFunctional","Tate functionals","definition","GppVerify.Tate.Local","Tate theory and adeles","proved",
  "def tateFunctional (χ : ℂ → ℂ) : ℂ := 0  -- local zeta integral, schematic",
  "Sample entry. Local zeta integrals in Tate's thesis, schematically.",["haar-measure-normalisation"]),
 ("adele-ring-def","GppVerify.Tate.adeleRing","The adele ring","definition","GppVerify.Tate.Local","Tate theory and adeles","proved",
  "def adeleRing : Type := RestrictedProduct (fun p : Nat.Primes => ℚ_[p])",
  "Sample entry. The adele ring as a restricted product over the places.",["tate-functional-def"]),
 ("global-zeta-integral","GppVerify.Tate.globalZetaIntegral","The global zeta integral","theorem","GppVerify.Tate.Global","Tate theory and adeles","stub",
  "theorem globalZetaIntegral : True  -- factorisation over places",
  "Sample entry (stub). Factorisation of the global zeta integral over the places.",
  ["adele-ring-def","tate-functional-def","global-compatibility"]),
 ("finite-lattice-gap","GppVerify.Lattice.finiteLatticeGap","Finite lattice gap","theorem","GppVerify.Lattice.Gap","Lattice and gaps","proved",
  "theorem finiteLatticeGap : 0 < latticeGap  -- finite model, falsifier role",
  "Sample entry. A finite lattice model; finite work serves as falsifier, not as the infinite operator.",[]),
 ("fock-gibbs-state","GppVerify.Lattice.fockGibbs","Fock–Gibbs state","definition","GppVerify.Lattice.Gap","Lattice and gaps","proved",
  "def fockGibbs (β : ℝ) : State := gibbsState β",
  "Sample entry. The Gibbs state on Fock space at inverse temperature β.",["fock-space-def","finite-lattice-gap"]),
 ("prime-screening-onset","GppVerify.Lattice.primeScreeningOnset","Prime screening onset","theorem","GppVerify.Lattice.Gap","Lattice and gaps","open",
  "theorem primeScreeningOnset : True  -- onset scale to be located",
  "Sample entry (open). The scale at which prime screening sets in, past log 2 where the primes enter.",
  ["finite-lattice-gap","e-corr-sewing-identity"]),
]

TOPIC_BLURB = {
 "Shadow and s = Δ": "The shadow involution, the disk coordinate, and the identification of Riemann's s with Δ.",
 "Sewing and e_corr": "The sewing identity and its correction term e_corr, the centre of the identification programme.",
 "Zeta and zeros": "The zeta function, its zeros, and the shifted controls that separate self-dual data.",
 "Analysis foundations": "Measure, orthogonality, and the analytic machinery the local computations stand on.",
 "Virasoro and Fock space": "Witt and Virasoro algebras, Fock space, and their tie to the identification.",
 "Tate theory and adeles": "Local zeta integrals, adeles, and factorisation over the places.",
 "Lattice and gaps": "Finite lattice models and gap estimates, in their falsifier role.",
}
MODULE_BLURB = {
 "GppVerify.Shadow.Basic": "The shadow involution Δ ↦ 1 − Δ at d = 1 and its fixed line.",
 "GppVerify.Shadow.Disk": "The disk coordinate w = s/(1−s): unit circle, hemispheres, anti-origin.",
 "GppVerify.Identification.Main": "The s = Δ identification and its consequence for the Riemann hypothesis statement.",
 "GppVerify.Sewing.ECorr": "e_corr and the sewing identity.",
 "GppVerify.Sewing.Places": "Local data at the finite and archimedean places, and global compatibility.",
 "GppVerify.Zeta.Basic": "Zeta, its zeros, and the control function F_θ.",
 "GppVerify.Analysis.Haar": "Haar measure, Schur orthogonality, reference-measure covariance.",
 "GppVerify.Virasoro.Witt": "The Witt algebra and its Virasoro central extension.",
 "GppVerify.Virasoro.Fock": "Fock space and the direct-integral tie.",
 "GppVerify.Tate.Local": "Tate functionals and the adele ring.",
 "GppVerify.Tate.Global": "The global zeta integral and factorisation over places.",
 "GppVerify.Lattice.Gap": "Finite lattice gaps, Gibbs states, prime screening.",
}

# --- Provenance / citations / aliases (sample values, labelled sample) ---
# Real entries get these fields from the data lanes; the sample values below
# demonstrate every label the canon supports. GPP-native-novel is used only
# where canon facts support it (the identification-implies-RH implication,
# merged to GPPVerify main); the Alpöge entry is the external-imported
# example; Haar/Schur are classical-transcribed; two entries are left
# unclassified-audit-pending on purpose. No numerical-evidence sample: no
# sample entry is numerical evidence, and the label is not faked.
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
             "title": "s = Δ: The Riemann CFT", "url": "https://goldenphysics.org",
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
WITT = {"authors": ["Ernst Witt"], "year": 1937,
        "title": "Treue Darstellung Liescher Ringe", "relation": "classical source"}
VIRASORO = {"authors": ["Miguel Virasoro"], "year": 1970,
            "title": "Subsidiary conditions and ghosts in dual-resonance models",
            "doi": "10.1103/PhysRevD.1.2933", "relation": "classical source"}
FOCK = {"authors": ["Vladimir Fock"], "year": 1932,
        "title": "Konfigurationsraum und zweite Quantelung",
        "relation": "classical source"}
DANIEL = ["Daniel Toupin"]

# slug -> provenance_label, provenance_note, aliases, authors, citations,
#         what_it_is, what_it_does (what/does only where written)
META = {
 "shadow-involution-def": ("definition-construction",
   "Sample. GPP's defining map at d = 1; the shadow involution itself is classical CFT data.",
   ["shadow map", "Δ ↦ 1 − Δ", "shadow transform"], DANIEL, [GPP_PAPER],
   "The map Δ ↦ 1 − Δ at d = 1: every conformal weight paired with its shadow.",
   "It is the involution whose fixed line, as a set, is Re Δ = 1/2, and the symmetry the whole identification is built on."),
 "shadow-fixed-line": ("gpp-formalization-known",
   "Sample. Elementary computation, formalized in GPPVerify. The line is fixed as a set, not point by point.",
   ["fixed line as a set", "Re Δ = 1/2", "critical line", "1/2 + it"], DANIEL, [GPP_PAPER],
   "The shadow involution fixes the line Re Δ = 1/2 as a set.",
   "It pairs each point 1/2 + it on the line with the point 1/2 − it, so the line is the axis of the half-turn about the centre 1/2."),
 "shadow-involution-involutive": ("gpp-formalization-known",
   "Sample. Immediate from the definition; formalized in GPPVerify.",
   ["involutive", "applying shadow twice"], DANIEL, [], "", ""),
 "disk-coordinate-def": ("definition-construction",
   "Sample. GPP's disk reading of the critical line; the Möbius coordinate itself is classical.",
   ["w = s/(1−s)", "Möbius coordinate", "disk coordinate"], DANIEL, [GPP_PAPER],
   "The coordinate w = s/(1−s), which sends the critical line to the unit circle.",
   "In this coordinate the shadow map reads w ↦ 1/w, so interior and exterior are the two parity copies."),
 "critical-line-unit-circle": ("gpp-formalization-known",
   "Sample. The modulus computation is elementary; its reading as the critical line is GPP's.",
   ["unit circle", "‖w‖ = 1", "critical line as circle"], DANIEL, [GPP_PAPER],
   "On Re s = 1/2 the disk coordinate has modulus one.",
   "It turns the fixed line into a circle, the form in which unitarity forces the zeros onto it."),
 "exterior-interior-parity": ("stub",
   "Sample stub. The identity is elementary; the parity reading is GPP's and the entry is not finished.",
   ["exterior interior", "parity copies"], DANIEL, [GPP_PAPER], "", ""),
 "anti-origin": ("definition-construction",
   "Sample. Daniel's coinage: infinity read as −0, paired with 0. Status open; the definition is the content.",
   ["minus zero", "-0", "infinity as anti-origin", "second origin"], DANIEL, [GPP_PAPER],
   "Infinity read as −0: the second origin, paired with 0.",
   "The discs pulled out by 0 and −0 give the four hemispheres and two spheres of the disk picture."),
 "four-hemispheres": ("conjecture-open",
   "Sample open obligation. Daniel's disk picture, statement still to be written in full.",
   ["4 hemispheres", "two spheres", "hemispheres"], DANIEL, [GPP_PAPER], "", ""),
 "s-equals-delta-identification": ("conjecture-open",
   "Sample open proposition. The identity s = Δ is not conditional; the current derivation/package is incomplete.",
   ["s = Δ", "ShadowIso", "the identification"], DANIEL, [GPP_PAPER],
   "The identification of Riemann's s with the shadow parameter Δ at d = 1.",
   "Once built, it reads the zeros' location off the fixed line of the shadow involution."),
 "identification-implies-rh": ("gpp-native-novel",
   "Sample. Canon-supported: the implication from the identification to Mathlib's RiemannHypothesis is merged in GPPVerify (PR #749).",
   ["identification implies RH", "ShadowIso implies RiemannHypothesis"], DANIEL,
   [GPP_PAPER, ALPOGE],
   "The implication from the s = Δ identification to Mathlib's RiemannHypothesis statement.",
   "It is the bridge that turns the identification, once built, into the zeros-on-the-line statement."),
 "e-corr-def": ("definition-construction",
   "Sample. GPP's sewing correction term, defined inside the identification programme.",
   ["e_corr", "sewing correction", "correction term"], DANIEL, [GPP_PAPER],
   "The correction term in the sewing identity, at the centre of the identification programme.",
   "Its operator weight is where the selecting data must come from; constant weight is refuted."),
 "e-corr-constant-weight-refuted": ("falsifier-nogo",
   "Sample. Canon-supported falsifier: constant-weight e_corr is refuted; the weight must be derived, never defined by fiat.",
   ["constant weight refuted", "no constant e_corr"], DANIEL, [GPP_PAPER], "", ""),
 "e-corr-sewing-identity": ("conjecture-open",
   "Sample open obligation: to be derived rather than adjoined.",
   ["sewing identity", "e_corr symmetry"], DANIEL, [GPP_PAPER],
   "The sewing identity for e_corr under the shadow map.",
   "It is one of the items still to derive; the must in s = Δ lives here."),
 "finite-place-characters": ("conjecture-open",
   "Sample open obligation: finite-place unitary characters and Tate functionals, to derive rather than adjoin. Independence from the present package is established.",
   ["finite places", "unitary characters", "Tate functionals"], DANIEL, [TATE, GPP_PAPER], "", ""),
 "global-compatibility": ("conjecture-open",
   "Sample open obligation: compatibility across places, to derive rather than adjoin; the fold cannot derive it.",
   ["global compatibility", "product formula compatibility"], DANIEL, [TATE, GPP_PAPER], "", ""),
 "archimedean-character": ("stub",
   "Sample stub: archimedean character trivial on ℝ>0, to derive rather than adjoin.",
   ["archimedean place", "trivial on positive reals"], DANIEL, [TATE], "", ""),
 "zeta-zeros-on-line-statement": ("external-imported",
   "Sample. The Riemann hypothesis statement is proved by Alpöge (2026-11) and imported; GPP's mission is the theory of why the zeros are on the line.",
   ["Riemann hypothesis", "RH statement", "zeros on the line"], ["Levent Alpöge"],
   [ALPOGE, RIEMANN],
   "The statement that the nontrivial zeros of ζ lie on Re s = 1/2, proved externally by Alpöge.",
   "GPP imports the statement and builds the explanation: s = Δ, with Re Δ = 1/2 forced by unitarity."),
 "control-function-theta": ("definition-construction",
   "Sample. GPP's shifted control datum F_θ, defined to separate self-dual data from shifted controls.",
   ["F_θ", "F theta", "shifted control", "control datum"], DANIEL, [GPP_PAPER],
   "F_θ, the shifted control against which self-dual data are separated.",
   "Any principle-grade argument must separate ζ from F_θ; discriminating power lives in the carrier, not the rates."),
 "self-dual-separation": ("stub",
   "Sample stub. The fixed-locus separation statement is under construction.",
   ["self-dual data", "fixed-locus principle", "separation"], DANIEL, [GPP_PAPER], "", ""),
 "haar-measure-normalisation": ("classical-transcribed",
   "Sample. Classical Haar measure theory, transcribed into the form the local computations use.",
   ["Haar measure", "invariant measure"], ["Alfréd Haar"], [HAAR],
   "Normalisation of Haar measure used across the local computations.",
   "It fixes the reference measures against which Tate functionals and pairings are computed."),
 "schur-orthogonality": ("classical-transcribed",
   "Sample. Classical Schur orthogonality, transcribed for the sewing computations.",
   ["Schur orthogonality", "matrix coefficients"], ["Issai Schur"], [SCHUR], "", ""),
 "reference-measure-covariance": ("conjecture-open",
   "Sample open obligation: the cheapest test of the quotient/half-density framing.",
   ["reference measure", "covariance of e_corr", "half-density framing"], DANIEL, [GPP_PAPER], "", ""),
 "witt-algebra-def": ("definition-construction",
   "Sample. The Witt algebra, defined in GPPVerify as Laurent polynomial vector fields on the circle.",
   ["Witt algebra", "vector fields on the circle"], ["Ernst Witt"], [WITT], "", ""),
 "virasoro-central-extension": ("stub",
   "Sample stub. The central-charge convention must be stated with any value (Lean c = 1 + 12τ², τ label).",
   ["Virasoro algebra", "central extension", "central charge"], ["Miguel Virasoro"],
   [VIRASORO], "", ""),
 "fock-space-def": ("definition-construction",
   "Sample. The bosonic Fock space carrying the Virasoro action, as constructed in GPPVerify.",
   ["Fock space", "bosonic Fock"], ["Vladimir Fock"], [FOCK], "", ""),
 "direct-integral-tie": ("conjecture-open",
   "Sample open obligation. The finite Virasoro/Fock tie does not yet tie to the zero space.",
   ["direct integral", "finite tie", "zero space tie"], DANIEL, [GPP_PAPER], "", ""),
 "tate-functional-def": ("definition-construction",
   "Sample. Local zeta integrals in Tate's thesis, defined schematically in GPPVerify.",
   ["Tate functional", "local zeta integral"], ["John Tate"], [TATE],
   "The local zeta integral pairing a Schwartz function with a unitary character at a place.",
   "Factorised over places, Tate functionals are the local data the sewing identity must assemble."),
 "adele-ring-def": ("definition-construction",
   "Sample. The adele ring as a restricted product over the places.",
   ["adeles", "adele ring", "restricted product"], ["Claude Chevalley", "André Weil"],
   [TATE], "", ""),
 "global-zeta-integral": ("stub",
   "Sample stub. Factorisation of the global zeta integral over the places.",
   ["global zeta integral", "factorisation over places"], ["John Tate"], [TATE], "", ""),
 "finite-lattice-gap": ("unclassified-audit-pending",
   "Sample. Provenance not yet audited: finite work serves as falsifier, not as the infinite operator, and the label awaits audit.",
   ["lattice gap", "finite lattice"], DANIEL, [], "", ""),
 "fock-gibbs-state": ("unclassified-audit-pending",
   "Sample. Provenance not yet audited.",
   ["Gibbs state", "Fock Gibbs"], DANIEL, [FOCK], "", ""),
 "prime-screening-onset": ("conjecture-open",
   "Sample open obligation. The onset scale, past log 2 where the primes enter, is still to be located.",
   ["prime screening", "screening onset", "log 2"], DANIEL, [GPP_PAPER], "", ""),
}

def main():
    dependents = {e[0]: [] for e in E}
    for e in E:
        for d in e[9]:
            dependents[d].append(e[0])
    entries = []
    for slug, name, title, kind, module, topic, status, stmt, doc, deps in E:
        label, note, aliases, authors, citations, what, does = META[slug]
        search_text = " ".join([
            title, name, slug, kind, module, topic, status, label,
            PROVENANCE_TEXT[label], note, " ".join(aliases), " ".join(authors),
            doc, stmt, what, does,
            " ".join(" ".join([", ".join(c.get("authors", [])), str(c.get("year", "")),
                               c.get("title", ""), c.get("arxiv", ""), c.get("doi", ""),
                               c.get("url", ""), c.get("relation", "")])
                     for c in citations),
        ])
        entries.append({
            "slug": slug, "name": name, "title": title, "kind": kind,
            "module": module, "topic": topic, "statement": stmt, "docstring": doc,
            "status": status,
            "entry_state": {"proved": "complete", "stub": "stub", "open": "open"}[status],
            "explanation": "", "what_it_is": what, "what_it_does": does,
            "aliases": aliases, "authors": authors, "citations": citations,
            "provenance_label": label, "provenance_note": note,
            "figures": figures_for(ENTRY_FIGURES, slug),
            "search_text": search_text,
            "dependencies": deps, "dependents": dependents[slug],
            "source_url": "https://github.com/GoldenPhysicsProject/GPPVerify",
            "pinned_commit": PINNED,
        })
    modules = []
    for mod in sorted({e["module"] for e in entries}):
        es = [e for e in entries if e["module"] == mod]
        modules.append({
            "name": mod, "slug": mod.lower().replace(".", "-"),
            "title": mod.rsplit(".", 1)[-1], "topic": es[0]["topic"],
            "description": MODULE_BLURB.get(mod, ""),
            "figures": figures_for(MODULE_FIGURES, mod),
            "entries": [e["slug"] for e in es],
            "counts": {s: sum(1 for e in es if e["status"] == s)
                       for s in ("proved", "stub", "open")},
            "source_url": "https://github.com/GoldenPhysicsProject/GPPVerify",
            "pinned_commit": PINNED,
        })
    counts = {
        "modules": len(modules), "entries": len(entries),
        "proved": sum(1 for e in entries if e["status"] == "proved"),
        "stub": sum(1 for e in entries if e["status"] == "stub"),
        "open": sum(1 for e in entries if e["status"] == "open"),
        "topics": len({e["topic"] for e in entries}),
    }
    prov_counts = {l: sum(1 for e in entries if e["provenance_label"] == l)
                   for l in PROVENANCE_TEXT}
    coverage = {"pinned_commit": PINNED, "generated_at": "sample",
                "sample": True, "counts": counts,
                "provenance_counts": prov_counts,
                "topics": [{"name": t, "description": TOPIC_BLURB[t],
                            "entries": sum(1 for e in entries if e["topic"] == t)}
                           for t in TOPIC_BLURB]}
    graph = {
        "pinned_commit": PINNED, "sample": True,
        "nodes": [{"slug": e["slug"], "name": e["name"], "title": e["title"],
                   "kind": e["kind"], "module": e["module"], "topic": e["topic"],
                   "status": e["status"],
                   "provenance_label": e["provenance_label"]} for e in entries],
        "edges": [{"source": d, "target": e["slug"]}
                  for e in entries for d in e["dependencies"]],
    }
    concepts = {"pinned_commit": PINNED, "sample": False, "concepts": [
        {"slug": "s-equals-delta", "title": "s = Δ", "aliases": ["the identification", "s equals delta"], "authors": ["Daniel Toupin"],
         "summary": "Riemann's s is the shadow parameter Δ at d = 1. The identity is not conditional; the current derivation and package are incomplete.",
         "page": "concepts/s-equals-delta.html",
         "related": ["s-equals-delta-identification", "identification-implies-rh", "shadow-fixed-line"]},
        {"slug": "shadow-involution-and-disk", "title": "The shadow involution and the disk", "aliases": ["shadow map", "disk coordinate", "unit circle"], "authors": ["Daniel Toupin"],
         "summary": "Δ ↦ 1 − Δ at d = 1 fixes the line Re Δ = 1/2 as a set, sending 1/2 + it to 1/2 − it; in w = s/(1−s) the critical line is the unit circle.",
         "page": "concepts/shadow-involution-and-disk.html",
         "related": ["shadow-involution-def", "disk-coordinate-def", "critical-line-unit-circle", "anti-origin"]},
        {"slug": "e-corr-and-sewing", "title": "e_corr and the sewing identity", "aliases": ["sewing correction"], "authors": ["Daniel Toupin"],
         "summary": "The sewing correction e_corr is the centre of the identification programme; constant-weight e_corr is refuted.",
         "page": "concepts/e-corr-and-sewing.html",
         "related": ["e-corr-def", "e-corr-constant-weight-refuted", "e-corr-sewing-identity"]},
        {"slug": "blueprint-and-canon", "title": "The blueprint and the canon", "aliases": ["canon", "provenance labels"], "authors": ["Daniel Toupin"],
         "summary": "The blueprint is the curated narrative layer; the encyclopedia states what exists and is proved, and labels the rest.",
         "page": "concepts/blueprint-and-canon.html",
         "related": ["zeta-zeros-on-line-statement"]},
    ]}
    for concept in concepts["concepts"]:
        concept["figures"] = figures_for(CONCEPT_FIGURES, concept["slug"])
    files = {
        "entries.json": {"pinned_commit": PINNED, "sample": True,
                         "counts": counts, "entries": entries},
        "module-entries.json": {"pinned_commit": PINNED, "sample": True,
                                "modules": modules},
        "coverage.json": coverage,
        "graph.json": graph,
        "concepts.json": concepts,
    }
    real_data = (ROOT / "data" / "index.json").exists()
    for name, data in files.items():
        p = ROOT / "sample-data" / name
        p.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
        if not real_data:
            shutil.copyfile(p, ROOT / "data" / name)
    if real_data:
        print("real split data present in data/; sample-data/ regenerated only")
    print(f"sample data: {counts['entries']} entries, {counts['modules']} modules, "
          f"{len(graph['edges'])} edges, counts={counts}")
    print(f"provenance (sample): {prov_counts}")

if __name__ == "__main__":
    main()
