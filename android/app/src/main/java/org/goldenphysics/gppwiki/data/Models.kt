package org.goldenphysics.gppwiki.data

/**
 * Data contract shared with the web encyclopedia. The same generated JSON
 * feeds both; see tools/sync-data.sh for how real data replaces the
 * bundled sample under assets/data/.
 *
 * Entries may also carry aliases, authors, citations, a provenance
 * label/note, what-it-is / what-it-does explanation text, figures, and a
 * producer-built search_text. All are optional; parsing is defensive and
 * missing provenance reads as unclassified, audit pending. Static
 * figures are labelled exact or illustrative; interactive simulations
 * are a separate lane that computes the actual mathematics and is never
 * presented as a proof, and they are not figure records.
 */

enum class EntryStatus {
    PROVED, STUB, OPEN, DEFINITION, UNKNOWN;

    companion object {
        fun from(raw: String): EntryStatus = when (raw.lowercase()) {
            "proved" -> PROVED
            "stub" -> STUB
            "open" -> OPEN
            "definition" -> DEFINITION
            else -> UNKNOWN
        }
    }

    val label: String
        get() = when (this) {
            PROVED -> "Proved"
            STUB -> "Stub"
            OPEN -> "Open"
            DEFINITION -> "Definition"
            UNKNOWN -> "Unclassified"
        }
}

/** Where a result comes from; [wire] is the JSON value, [label] is shown. */
enum class ProvenanceLabel(val wire: String, val label: String) {
    GPP_NATIVE_NOVEL("gpp-native-novel", "GPP-native novel result"),
    GPP_FORMALIZATION_KNOWN(
        "gpp-formalization-known", "GPP formalization of a known result"
    ),
    EXTERNAL_IMPORTED("external-imported", "Imported from external work"),
    CLASSICAL_TRANSCRIBED("classical-transcribed", "Classical result, transcribed"),
    DEFINITION_CONSTRUCTION("definition-construction", "Definition / construction"),
    FALSIFIER_NOGO("falsifier-nogo", "Falsifier / no-go result"),
    CONJECTURE_OPEN("conjecture-open", "Conjecture / open obligation"),
    STUB("stub", "Stub"),
    NUMERICAL_EVIDENCE("numerical-evidence", "Numerical evidence"),
    UNCLASSIFIED_AUDIT_PENDING(
        "unclassified-audit-pending", "Unclassified — audit pending"
    );

    companion object {
        fun from(raw: String): ProvenanceLabel =
            entries.firstOrNull { it.wire == raw.trim().lowercase() }
                ?: UNCLASSIFIED_AUDIT_PENDING
    }
}

data class Citation(
    val authors: List<String> = emptyList(),
    val year: String = "",
    val title: String = "",
    val arxiv: String = "",
    val doi: String = "",
    val url: String = "",
    val relation: String = "",
    val note: String = ""
) {
    /** One-line rendering; links are exposed separately for tapping. */
    val text: String
        get() = listOf(
            authors.joinToString(", "),
            if (year.isNotEmpty()) "($year)" else "",
            title,
            relation,
            note
        ).filter { it.isNotEmpty() }.joinToString(" ")

    val searchText: String
        get() = listOf(
            authors.joinToString(" "), year, title, arxiv, doi, url, relation, note
        ).joinToString(" ")

    /** (label, href) pairs for arXiv / DOI / URL, in that order. */
    val links: List<Pair<String, String>>
        get() {
            val out = mutableListOf<Pair<String, String>>()
            if (arxiv.isNotEmpty()) {
                val id = arxiv.removePrefix("arxiv:").removePrefix("arXiv:")
                val href = if (arxiv.startsWith("http")) arxiv
                    else "https://arxiv.org/abs/$id"
                out += "arXiv:$id" to href
            }
            if (doi.isNotEmpty()) {
                val id = doi.removePrefix("doi:").removePrefix("DOI:")
                val href = if (doi.startsWith("http")) doi
                    else "https://doi.org/$id"
                out += "DOI $id" to href
            }
            if (url.startsWith("http://") || url.startsWith("https://")) {
                out += "Link" to url
            }
            return out
        }
}

/**
 * One static figure record: {id, kind, title, caption, alt_text, src,
 * source, pinned_commit, data_basis, label?, table?}. The caption is
 * complete sentences and the label states whether the figure is exact,
 * illustrative, or numerical, so a schematic is never read as a proved
 * statement. Image assets are not bundled yet; the article screen shows
 * the title, caption, alt text, and any table rows as text.
 */
data class Figure(
    val id: String = "",
    val kind: String = "",
    val title: String = "",
    val caption: String = "",
    val altText: String = "",
    val src: String = "",
    val source: String = "",
    val pinnedCommit: String = "",
    val dataBasis: String = "",
    val label: String = "",
    val tableColumns: List<String> = emptyList(),
    val tableRows: List<List<String>> = emptyList()
) {
    val searchText: String
        get() = listOf(title, caption, altText, dataBasis, label)
            .joinToString(" ")
}

data class Entry(
    val slug: String,
    val name: String,
    val title: String,
    val kind: String,
    val module: String,
    val topic: String,
    val statement: String,
    val docstring: String,
    val status: EntryStatus,
    val entryState: String,
    val dependencies: List<String>,
    val dependents: List<String>,
    val sourceUrl: String,
    val aliases: List<String> = emptyList(),
    val authors: List<String> = emptyList(),
    val citations: List<Citation> = emptyList(),
    val provenanceLabel: ProvenanceLabel =
        ProvenanceLabel.UNCLASSIFIED_AUDIT_PENDING,
    val provenanceNote: String = "",
    val explanation: String = "",
    val whatItIs: String = "",
    val whatItDoes: String = "",
    /** Producer-built search text, when the generator supplies one. */
    val providedSearchText: String = "",
    val figures: List<Figure> = emptyList()
) {
    /**
     * Lowercase haystack for offline full-text search: title, Lean name,
     * aliases, authors, module, topic, status, provenance (wire value and
     * plain label), statement, docstring, explanation, citations, and the
     * producer search_text.
     */
    val searchHaystack: String by lazy {
        listOf(
            title, name, slug, kind, module, topic, status.label,
            provenanceLabel.wire, provenanceLabel.label, provenanceNote,
            aliases.joinToString(" "), authors.joinToString(" "),
            citations.joinToString(" ") { it.searchText },
            statement, docstring, explanation, whatItIs, whatItDoes,
            providedSearchText,
            figures.joinToString(" ") { it.searchText }
        ).joinToString("\n").lowercase()
    }
}

data class ModuleInfo(
    val module: String,
    val topic: String,
    val entryCount: Int,
    val proved: Int,
    val stub: Int,
    val open: Int,
    val slugs: List<String>,
    val figures: List<Figure> = emptyList()
)

data class TopicCoverage(
    val topic: String,
    val total: Int,
    val proved: Int,
    val stub: Int,
    val open: Int
)

data class Coverage(
    val generatedFrom: String,
    val totalEntries: Int,
    val totalModules: Int,
    val proved: Int,
    val stub: Int,
    val open: Int,
    val byTopic: List<TopicCoverage>
)

data class GraphEdge(val from: String, val to: String)

data class WikiData(
    val entries: List<Entry>,
    val modules: List<ModuleInfo>,
    val coverage: Coverage,
    val edges: List<GraphEdge>
) {
    private val bySlug: Map<String, Entry> = entries.associateBy { it.slug }
    private val byModule: Map<String, ModuleInfo> = modules.associateBy { it.module }

    fun entry(slug: String): Entry? = bySlug[slug]
    fun module(name: String): ModuleInfo? = byModule[name]
    fun entriesInModule(name: String): List<Entry> =
        entries.filter { it.module == name }
    fun entriesInTopic(topic: String): List<Entry> =
        entries.filter { it.topic == topic }

    /** Entry count per provenance label, in enum (filter-menu) order. */
    val provenanceCounts: Map<ProvenanceLabel, Int>
        get() = ProvenanceLabel.entries.associateWith { label ->
            entries.count { it.provenanceLabel == label }
        }

    val topics: List<String>
        get() = coverage.byTopic.map { it.topic }
            .ifEmpty { entries.map { it.topic }.distinct().sorted() }

    val isSampleData: Boolean
        get() = coverage.generatedFrom == "sample" ||
            entries.any { it.entryState == "sample" }
}
