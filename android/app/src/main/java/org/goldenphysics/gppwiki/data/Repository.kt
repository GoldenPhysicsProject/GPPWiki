package org.goldenphysics.gppwiki.data

import android.content.Context
import org.json.JSONArray
import org.json.JSONObject

/**
 * Loads the bundled encyclopedia data from assets/data/.
 *
 * Parsing uses org.json, which is part of the Android framework, so the
 * app carries no serialization dependency. Every field is read with an
 * opt* accessor and a default: a record missing an optional field still
 * renders, and unknown extra fields from newer generators are ignored.
 * That tolerance is deliberate — the generator lanes evolve the contract
 * independently of app releases.
 */
object WikiRepository {

    fun load(context: Context): WikiData {
        val entries = parseEntries(readAsset(context, "data/entries.json"))
        val modules = parseModules(readAsset(context, "data/modules.json"), entries)
        val coverage = parseCoverage(readAsset(context, "data/coverage.json"), entries, modules)
        val edges = parseGraph(readAsset(context, "data/graph.json"), entries)
        return WikiData(entries, modules, coverage, edges)
    }

    private fun readAsset(context: Context, path: String): String =
        try {
            context.assets.open(path).bufferedReader().use { it.readText() }
        } catch (e: Exception) {
            ""
        }

    private fun JSONArray.strings(): List<String> =
        (0 until length()).mapNotNull { optString(it).takeIf { s -> s.isNotEmpty() } }

    /** String list from an array of strings or {name}/{title} objects,
     *  or from a single string. Anything else reads as empty. */
    private fun JSONObject.stringList(vararg keys: String): List<String> {
        for (key in keys) {
            when (val v = opt(key)) {
                is JSONArray -> return (0 until v.length()).mapNotNull { i ->
                    when (val item = v.opt(i)) {
                        is String -> item.trim().takeIf { it.isNotEmpty() }
                        is JSONObject -> item.optString("slug")
                            .ifEmpty { item.optString("name") }
                            .ifEmpty { item.optString("title") }
                            .trim().takeIf { it.isNotEmpty() }
                        else -> null
                    }
                }
                is String -> if (v.isNotBlank()) return listOf(v.trim())
            }
        }
        return emptyList()
    }

    private fun parseCitations(o: JSONObject): List<Citation> {
        val arr = o.optJSONArray("citations") ?: return emptyList()
        return (0 until arr.length()).mapNotNull { i ->
            val c = arr.optJSONObject(i) ?: return@mapNotNull null
            val citation = Citation(
                authors = c.stringList("authors", "author"),
                // year may arrive as a number or a string; JSON null is absent
                year = c.opt("year")?.takeIf { it != JSONObject.NULL }
                    ?.toString()?.trim().orEmpty(),
                title = c.optString("title").trim(),
                arxiv = c.optString("arxiv").ifEmpty { c.optString("arxiv_id") }.trim(),
                doi = c.optString("doi").trim(),
                url = c.optString("url").trim(),
                relation = c.optString("relation").trim(),
                note = c.optString("note").trim()
            )
            citation.takeIf {
                it.title.isNotEmpty() || it.authors.isNotEmpty() ||
                    it.arxiv.isNotEmpty() || it.doi.isNotEmpty() ||
                    it.url.isNotEmpty()
            }
        }
    }

    /** Figure records, parsed defensively: a record without a kind in
     *  the enum, a title, a caption, and alt text is dropped rather than
     *  shown half-labelled. Table rows must match the column count. */
    private fun parseFigures(o: JSONObject): List<Figure> {
        val arr = o.optJSONArray("figures") ?: return emptyList()
        val kinds = setOf("diagram", "plot", "table", "dependency-graph")
        return (0 until arr.length()).mapNotNull { i ->
            val f = arr.optJSONObject(i) ?: return@mapNotNull null
            val kind = f.optString("kind").trim()
            val title = f.optString("title").trim()
            val caption = f.optString("caption").trim()
            val altText = f.optString("alt_text")
                .ifEmpty { f.optString("alt") }.trim()
            if (kind !in kinds || title.isEmpty() || caption.isEmpty() ||
                altText.isEmpty()
            ) {
                return@mapNotNull null
            }
            val table = f.optJSONObject("table")
            val columns = table?.optJSONArray("columns")?.strings()
                ?: emptyList()
            val rows = table?.optJSONArray("rows")?.let { rowArr ->
                (0 until rowArr.length()).mapNotNull { r ->
                    rowArr.optJSONArray(r)?.strings()
                        ?.takeIf { it.size == columns.size }
                }
            } ?: emptyList()
            Figure(
                id = f.optString("id").trim(),
                kind = kind,
                title = title,
                caption = caption,
                altText = altText,
                src = f.optString("src").trim(),
                source = f.optString("source").trim(),
                pinnedCommit = f.optString("pinned_commit").trim(),
                dataBasis = f.optString("data_basis").trim(),
                label = f.optString("label").trim(),
                tableColumns = if (rows.isEmpty()) emptyList() else columns,
                tableRows = rows
            )
        }
    }

    private fun parseEntries(raw: String): List<Entry> {
        if (raw.isBlank()) return emptyList()
        // Accept a bare array, or the web shape {entries: [...]}.
        val root = runCatching { JSONArray(raw) }.getOrNull()
            ?: runCatching { JSONObject(raw).optJSONArray("entries") }.getOrNull()
            ?: return emptyList()
        return (0 until root.length()).mapNotNull { i ->
            val o = root.optJSONObject(i) ?: return@mapNotNull null
            val slug = o.optString("slug")
            if (slug.isEmpty()) return@mapNotNull null
            // Provenance may be flat fields or a {label, note} object.
            val provObj = o.optJSONObject("provenance")
            val provRaw = o.optString("provenance_label")
                .ifEmpty { provObj?.optString("label").orEmpty() }
                .ifEmpty { o.optString("provenance") }
            // Explanation may be a string or a {what, does} object; the
            // what/does text may also arrive as flat fields.
            val explObj = o.optJSONObject("explanation")
            Entry(
                slug = slug,
                name = o.optString("name", slug),
                title = o.optString("title", o.optString("name", slug)),
                kind = o.optString("kind"),
                module = o.optString("module"),
                topic = o.optString("topic"),
                statement = o.optString("statement"),
                docstring = o.optString("docstring"),
                status = EntryStatus.from(o.optString("status")),
                entryState = o.optString("entry_state"),
                dependencies = o.stringList("dependencies"),
                dependents = o.stringList("dependents"),
                sourceUrl = o.optString("source_url"),
                aliases = o.stringList("aliases", "alias"),
                authors = o.stringList("authors", "author"),
                citations = parseCitations(o),
                provenanceLabel = ProvenanceLabel.from(provRaw),
                provenanceNote = o.optString("provenance_note")
                    .ifEmpty { provObj?.optString("note").orEmpty() },
                explanation = o.optString("explanation"),
                whatItIs = o.optString("what_it_is")
                    .ifEmpty { o.optString("explanation_what") }
                    .ifEmpty { explObj?.optString("what_it_is").orEmpty() }
                    .ifEmpty { explObj?.optString("what").orEmpty() },
                whatItDoes = o.optString("what_it_does")
                    .ifEmpty { o.optString("explanation_does") }
                    .ifEmpty { explObj?.optString("what_it_does").orEmpty() }
                    .ifEmpty { explObj?.optString("does").orEmpty() },
                providedSearchText = o.optString("search_text"),
                figures = parseFigures(o)
            )
        }
    }

    private fun parseModules(raw: String, entries: List<Entry>): List<ModuleInfo> {
        val parsed = if (raw.isBlank()) emptyList() else {
            val root = runCatching { JSONArray(raw) }.getOrNull()
            if (root == null) emptyList() else (0 until root.length()).mapNotNull { i ->
                val o = root.optJSONObject(i) ?: return@mapNotNull null
                val name = o.optString("module")
                if (name.isEmpty()) return@mapNotNull null
                ModuleInfo(
                    module = name,
                    topic = o.optString("topic"),
                    entryCount = o.optInt("entry_count", 0),
                    proved = o.optInt("proved", 0),
                    stub = o.optInt("stub", 0),
                    open = o.optInt("open", 0),
                    slugs = o.optJSONArray("slugs")?.strings() ?: emptyList(),
                    figures = parseFigures(o)
                )
            }
        }
        if (parsed.isNotEmpty()) return parsed.sortedBy { it.module }
        // Fall back to deriving module records from the entries themselves.
        return entries.groupBy { it.module }.map { (module, es) ->
            ModuleInfo(
                module = module,
                topic = es.firstOrNull()?.topic ?: "",
                entryCount = es.size,
                proved = es.count { it.status == EntryStatus.PROVED },
                stub = es.count { it.status == EntryStatus.STUB },
                open = es.count { it.status == EntryStatus.OPEN },
                slugs = es.map { it.slug }
            )
        }.sortedBy { it.module }
    }

    private fun parseCoverage(
        raw: String,
        entries: List<Entry>,
        modules: List<ModuleInfo>
    ): Coverage {
        val o = if (raw.isBlank()) null
            else runCatching { JSONObject(raw) }.getOrNull()
        val byTopic = o?.optJSONArray("by_topic")?.let { arr ->
            (0 until arr.length()).mapNotNull { i ->
                val t = arr.optJSONObject(i) ?: return@mapNotNull null
                val topic = t.optString("topic")
                if (topic.isEmpty()) null else TopicCoverage(
                    topic = topic,
                    total = t.optInt("total", 0),
                    proved = t.optInt("proved", 0),
                    stub = t.optInt("stub", 0),
                    open = t.optInt("open", 0)
                )
            }
        } ?: entries.groupBy { it.topic }.map { (topic, es) ->
            TopicCoverage(
                topic = topic,
                total = es.size,
                proved = es.count { it.status == EntryStatus.PROVED },
                stub = es.count { it.status == EntryStatus.STUB },
                open = es.count { it.status == EntryStatus.OPEN }
            )
        }.sortedBy { it.topic }

        return Coverage(
            generatedFrom = o?.optString("generated_from") ?: "",
            totalEntries = o?.optInt("total_entries", entries.size) ?: entries.size,
            totalModules = o?.optInt("total_modules", modules.size) ?: modules.size,
            proved = o?.optInt("proved", entries.count { it.status == EntryStatus.PROVED })
                ?: entries.count { it.status == EntryStatus.PROVED },
            stub = o?.optInt("stub", entries.count { it.status == EntryStatus.STUB })
                ?: entries.count { it.status == EntryStatus.STUB },
            open = o?.optInt("open", entries.count { it.status == EntryStatus.OPEN })
                ?: entries.count { it.status == EntryStatus.OPEN },
            byTopic = byTopic
        )
    }

    private fun parseGraph(raw: String, entries: List<Entry>): List<GraphEdge> {
        val parsed = if (raw.isBlank()) emptyList() else {
            val o = runCatching { JSONObject(raw) }.getOrNull()
            val arr = o?.optJSONArray("edges")
            if (arr == null) emptyList() else (0 until arr.length()).mapNotNull { i ->
                val e = arr.optJSONObject(i) ?: return@mapNotNull null
                val from = e.optString("from")
                val to = e.optString("to")
                if (from.isEmpty() || to.isEmpty()) null else GraphEdge(from, to)
            }
        }
        if (parsed.isNotEmpty()) return parsed
        return entries.flatMap { entry ->
            entry.dependencies.map { GraphEdge(entry.slug, it) }
        }
    }

    /**
     * Offline full-text search over the bundled entries. Whitespace-split
     * tokens must all match (AND) against the entry haystack — title, name,
     * aliases, authors, citations, provenance, explanation, producer
     * search_text. Title, alias and author hits rank first. Optional
     * [status] / [provenance] filters narrow the result; with a blank
     * query and a filter set, the filtered entries are returned as a
     * browse list.
     */
    fun search(
        data: WikiData,
        query: String,
        status: EntryStatus? = null,
        provenance: ProvenanceLabel? = null
    ): List<Entry> {
        val filtered = data.entries.filter { entry ->
            (status == null || entry.status == status) &&
                (provenance == null || entry.provenanceLabel == provenance)
        }
        val tokens = query.lowercase().split(Regex("\\s+")).filter { it.isNotEmpty() }
        if (tokens.isEmpty()) {
            return if (status == null && provenance == null) emptyList()
            else filtered.sortedBy { it.title.lowercase() }
        }
        return filtered
            .filter { entry -> tokens.all { it in entry.searchHaystack } }
            .sortedByDescending { entry ->
                val title = entry.title.lowercase()
                val name = entry.name.lowercase()
                val aliases = entry.aliases.map { it.lowercase() }
                val authors = entry.authors.joinToString(" ").lowercase()
                tokens.sumOf { token ->
                    (if (title.startsWith(token)) 5 else if (token in title) 4 else 0) +
                        (if (aliases.any { it == token || it.startsWith(token) }) 4 else 0) +
                        (if (token in name) 3 else 0) +
                        (if (token in authors) 2 else 0) +
                        (if (token in entry.module.lowercase()) 1 else 0)
                }
            }
    }
}
