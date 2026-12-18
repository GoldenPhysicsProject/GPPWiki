/* GPPWiki shared runtime: theme, tolerant data loading, header search.
   Data contract (see README.md): JSON fetched at runtime from data/.
   Every file is optional and shape-tolerant so real generated data from the
   extraction / entries lanes drops in without code changes; anything missing
   in data/ falls back to sample-data/. Entries may carry aliases, authors,
   citations, a provenance label/note, what-it-is / what-it-does explanation
   text, and a producer-built search_text; all are optional and parsed
   defensively (missing provenance reads as unclassified, audit pending).
   Entries, modules, and concepts may also carry figures[] records
   ({id, kind, title, caption, alt_text, src, source, pinned_commit,
   data_basis, label?, table?}); static figures are labelled exact or
   illustrative, and interactive simulations are a separate lane that
   computes the actual mathematics and is never presented as a proof. */
(function () {
  "use strict";
  var BASE = document.body.getAttribute("data-base") || "./";

  /* Provenance labels: wire value -> plain-language label shown to readers.
     Order is the filter-menu order. Unknown or missing values normalise to
     unclassified-audit-pending rather than being guessed at. */
  var PROVENANCE_LABELS = {
    "gpp-native-novel": "GPP-native novel result",
    "gpp-formalization-known": "GPP formalization of a known result",
    "external-imported": "Imported from external work",
    "classical-transcribed": "Classical result, transcribed",
    "definition-construction": "Definition / construction",
    "falsifier-nogo": "Falsifier / no-go result",
    "conjecture-open": "Conjecture / open obligation",
    "stub": "Stub",
    "numerical-evidence": "Numerical evidence",
    "unclassified-audit-pending": "Unclassified — audit pending"
  };
  var PROVENANCE_ORDER = Object.keys(PROVENANCE_LABELS);
  function provenanceOf(e) {
    var raw = e && (e.provenance_label ||
      (e.provenance && typeof e.provenance === "object" ? e.provenance.label : e.provenance));
    raw = String(raw || "").trim().toLowerCase();
    return PROVENANCE_LABELS[raw] ? raw : "unclassified-audit-pending";
  }
  function provenanceText(label) {
    return PROVENANCE_LABELS[label] || PROVENANCE_LABELS["unclassified-audit-pending"];
  }

  /* ---------- theme ---------- */
  var saved = null;
  try { saved = localStorage.getItem("gppwiki-theme"); } catch (e) {}
  if (saved === "light" || saved === "dark") {
    document.documentElement.setAttribute("data-theme", saved);
  }
  function themeLabel() {
    var t = document.documentElement.getAttribute("data-theme") === "light" ? "Dark" : "Light";
    document.querySelectorAll(".theme-btn").forEach(function (b) {
      b.textContent = t + " theme";
      b.setAttribute("aria-label", "Switch to " + t.toLowerCase() + " theme");
    });
  }
  document.addEventListener("DOMContentLoaded", function () {
    themeLabel();
    document.querySelectorAll(".theme-btn").forEach(function (b) {
      b.addEventListener("click", function () {
        var next = document.documentElement.getAttribute("data-theme") === "light" ? "dark" : "light";
        document.documentElement.setAttribute("data-theme", next);
        try { localStorage.setItem("gppwiki-theme", next); } catch (e) {}
        themeLabel();
        document.dispatchEvent(new CustomEvent("gppwiki:theme"));
      });
    });
  });

  /* ---------- helpers ---------- */
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function slugify(s) {
    return String(s || "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
  }
  function statusOf(e) {
    var s = String((e && e.status) || "").toLowerCase();
    if (s === "proved" || s === "complete" || s === "done") return "proved";
    if (s === "stub") return "stub";
    if (s === "definition") return "definition";
    if (s === "open") return "open";
    /* Sample data carried status in entry_state; real data keeps the two
       apart, because a generated entry is not an open obligation. */
    var state = String((e && e.entry_state) || "").toLowerCase();
    if (state === "complete") return "proved";
    if (state === "stub") return "stub";
    if (state === "open") return "open";
    return "open";
  }
  function badge(status) {
    return '<span class="badge ' + status + '">' + status + "</span>";
  }
  function provenanceBadge(entryOrLabel) {
    var label = typeof entryOrLabel === "string" && PROVENANCE_LABELS[entryOrLabel]
      ? entryOrLabel : provenanceOf(entryOrLabel);
    return '<span class="badge provenance prov-' + label + '" title="Provenance: ' +
      esc(label) + '">' + esc(provenanceText(label)) + "</span>";
  }
  /* String lists that may arrive as strings, or objects with a name/title. */
  function stringList(v) {
    if (typeof v === "string") return v.trim() ? [v.trim()] : [];
    if (!Array.isArray(v)) return [];
    return v.map(function (x) {
      if (typeof x === "string") return x.trim();
      if (x && typeof x === "object") return String(x.name || x.title || "").trim();
      return "";
    }).filter(Boolean);
  }
  function normaliseCitation(c) {
    if (!c || typeof c !== "object") return null;
    var out = {
      authors: stringList(c.authors || c.author),
      year: c.year == null ? "" : String(c.year),
      title: String(c.title || "").trim(),
      arxiv: String(c.arxiv || c.arxiv_id || "").trim(),
      doi: String(c.doi || "").trim(),
      url: String(c.url || "").trim(),
      relation: String(c.relation || "").trim(),
      note: String(c.note || "").trim()
    };
    return (out.title || out.authors.length || out.arxiv || out.doi || out.url) ? out : null;
  }
  function citationText(c) {
    return [c.authors.join(", "), c.year, c.title, c.arxiv, c.doi, c.url, c.relation, c.note]
      .filter(Boolean).join(" ");
  }
  function safeHref(url) {
    return /^https?:\/\//i.test(url || "") ? url : "";
  }
  function citationLinks(c) {
    var links = [];
    if (c.arxiv) {
      var ax = safeHref(c.arxiv) || "https://arxiv.org/abs/" +
        encodeURIComponent(c.arxiv.replace(/^arxiv:/i, ""));
      links.push({ label: "arXiv:" + c.arxiv.replace(/^arxiv:/i, ""), href: ax });
    }
    if (c.doi) {
      var doi = c.doi.replace(/^doi:/i, "");
      links.push({ label: "DOI " + doi,
                   href: safeHref(c.doi) || "https://doi.org/" + encodeURI(doi) });
    }
    if (c.url && safeHref(c.url)) links.push({ label: "Link", href: c.url });
    return links;
  }
  function citationHtml(c) {
    var head = [c.authors.join(", "), c.year ? "(" + c.year + ")" : ""]
      .filter(Boolean).join(" ");
    var links = citationLinks(c).map(function (l) {
      return '<a href="' + esc(l.href) + '" rel="noopener">' + esc(l.label) + "</a>";
    }).join(" · ");
    return "<li>" + (head ? esc(head) + ". " : "") +
      (c.title ? "<em>" + esc(c.title) + "</em>. " : "") +
      (c.relation ? '<span class="cite-relation">' + esc(c.relation) + "</span> " : "") +
      (c.note ? '<span class="cite-note">' + esc(c.note) + "</span> " : "") +
      (links ? '<span class="cite-links">' + links + "</span>" : "") + "</li>";
  }
  /* Figures: diagram | plot | table | dependency-graph. A record is
     rendered only when it carries a title, a caption in complete
     sentences, and alt text; anything malformed is dropped rather than
     shown half-labelled. src is a relative asset path resolved against
     the site base, or inline SVG markup (script and event handlers are
     stripped). A table figure with table data renders as a text table. */
  var FIGURE_KINDS = { "diagram": 1, "plot": 1, "table": 1,
                       "dependency-graph": 1 };
  function normaliseFigure(f) {
    if (!f || typeof f !== "object") return null;
    var out = {
      id: String(f.id || "").trim(),
      kind: String(f.kind || "").trim(),
      title: String(f.title || "").trim(),
      caption: String(f.caption || "").trim(),
      alt_text: String(f.alt_text || f.alt || "").trim(),
      src: String(f.src || "").trim(),
      source: String(f.source || "").trim(),
      pinned_commit: String(f.pinned_commit || "").trim(),
      data_basis: String(f.data_basis || "").trim(),
      label: String(f.label || "").trim(),
      table: null
    };
    if (!FIGURE_KINDS[out.kind] || !out.title || !out.caption ||
        !out.alt_text) return null;
    if (f.table && Array.isArray(f.table.columns) &&
        Array.isArray(f.table.rows)) {
      var cols = f.table.columns.map(function (c) { return String(c); });
      var rows = f.table.rows.filter(function (r) {
        return Array.isArray(r) && r.length === cols.length;
      }).map(function (r) {
        return r.map(function (c) { return String(c); });
      });
      if (cols.length && rows.length) out.table = { columns: cols, rows: rows };
    }
    if (!out.table && !out.src) return null;
    return out;
  }
  function normaliseFigures(v) {
    return (Array.isArray(v) ? v : []).map(normaliseFigure).filter(Boolean);
  }
  function figureSrc(src) {
    if (/^https?:\/\//i.test(src)) return ""; /* assets are in-tree */
    var clean = src.replace(/^\.\//, "").replace(/^\//, "");
    if (clean.indexOf("..") >= 0) return "";
    return BASE + clean;
  }
  function figureHtml(f) {
    var media = "";
    if (f.table) {
      media = '<div class="figure-table"><table><caption class="sr-only">' +
        esc(f.alt_text) + "</caption><thead><tr>" +
        f.table.columns.map(function (c) {
          return '<th scope="col">' + esc(c) + "</th>";
        }).join("") + "</tr></thead><tbody>" +
        f.table.rows.map(function (r) {
          return "<tr>" + r.map(function (c) {
            return "<td>" + esc(c) + "</td>";
          }).join("") + "</tr>";
        }).join("") + "</tbody></table></div>";
    } else if (f.src.indexOf("<svg") === 0) {
      media = '<div class="figure-media" role="img" aria-label="' +
        esc(f.alt_text) + '">' +
        f.src.replace(/<script[\s\S]*?<\/script>/gi, "")
             .replace(/\son\w+\s*=\s*("[^"]*"|'[^']*')/gi, "")
             .replace(/javascript:/gi, "") + "</div>";
    } else {
      var href = figureSrc(f.src);
      if (!href) return "";
      media = '<img src="' + esc(href) + '" alt="' + esc(f.alt_text) +
        '" loading="lazy">';
    }
    var meta = [f.label, f.data_basis,
                f.pinned_commit ? "Pinned commit " + f.pinned_commit : "",
                f.source ? "Source: " + f.source : ""]
      .filter(Boolean).join(" · ");
    return '<figure class="wiki-figure"' +
      (f.id ? ' id="fig-' + esc(f.id) + '"' : "") + ">" + media +
      "<figcaption><strong>" + esc(f.title) + ".</strong> " +
      esc(f.caption) +
      (meta ? ' <span class="figure-meta">' + esc(meta) + "</span>" : "") +
      "</figcaption></figure>";
  }
  function figuresHtml(record) {
    var figs = normaliseFigures(record && record.figures);
    if (!figs.length) return "";
    return '<section class="figures" aria-label="Figures">' +
      figs.map(figureHtml).join("") + "</section>";
  }
  /* "What it is" / "What it does" from whichever shape the producer used:
     what_it_is/what_it_does, explanation_what/explanation_does, or an
     explanation object. A plain explanation string stays a plain string. */
  function explanationParts(e) {
    var ex = (e && e.explanation && typeof e.explanation === "object") ? e.explanation : {};
    return {
      what: String((e && (e.what_it_is || e.explanation_what)) || ex.what_it_is || ex.what || ""),
      does: String((e && (e.what_it_does || e.explanation_does)) || ex.what_it_does || ex.does || ""),
      plain: typeof (e && e.explanation) === "string" ? e.explanation : ""
    };
  }
  function articleUrl(slug) { return BASE + "article.html?slug=" + encodeURIComponent(slug); }
  function moduleUrl(name) { return BASE + "module.html?name=" + encodeURIComponent(name); }
  function conceptUrl(c) {
    return c.page ? BASE + c.page : BASE + "concept.html?slug=" + encodeURIComponent(c.slug);
  }

  /* ---------- tolerant loading ---------- */
  function fetchJson(path) {
    return fetch(path, { cache: "no-cache" }).then(function (r) {
      if (!r.ok) throw new Error(r.status + " " + path);
      return r.json();
    });
  }
  function loadFile(name) {
    return fetchJson(BASE + "data/" + name).catch(function () {
      return fetchJson(BASE + "sample-data/" + name).catch(function () { return null; });
    });
  }
  function asArray(data, keys) {
    if (!data) return [];
    if (Array.isArray(data)) return data;
    for (var i = 0; i < keys.length; i++) {
      if (Array.isArray(data[keys[i]])) return data[keys[i]];
    }
    return [];
  }
  function normaliseEntry(e) {
    e = Object.assign({}, e);
    e.slug = e.slug || slugify(e.name || e.title);
    e.title = e.title || e.name || e.slug;
    e.name = e.name || e.title;
    e.kind = e.kind || "theorem";
    e.module = e.module || "";
    e.topic = e.topic || "Unclassified";
    e.status = statusOf(e);
    e.aliases = stringList(e.aliases || e.alias);
    e.authors = stringList(e.authors || e.author);
    e.citations = (Array.isArray(e.citations) ? e.citations : [])
      .map(normaliseCitation).filter(Boolean);
    e.provenance_label = provenanceOf(e);
    e.provenance_note = String(e.provenance_note ||
      (e.provenance && typeof e.provenance === "object" ? e.provenance.note : "") || "");
    e.search_text = typeof e.search_text === "string" ? e.search_text : "";
    e.figures = normaliseFigures(e.figures);
    var parts = explanationParts(e);
    e.what_it_is = parts.what;
    e.what_it_does = parts.does;
    if (typeof e.explanation !== "string") e.explanation = parts.plain;
    e.dependencies = asArray(e.dependencies, []).map(function (d) {
      return typeof d === "string" ? d : (d.slug || slugify(d.name || ""));
    }).filter(Boolean);
    e.dependents = asArray(e.dependents, []).map(function (d) {
      return typeof d === "string" ? d : (d.slug || slugify(d.name || ""));
    }).filter(Boolean);
    return e;
  }

  var cache = null;
  var splitManifest = null;
  var topicCache = {};
  /* Real data are split by topic (data/index.json manifest, a slim
     search index, and one entries-<topic>.json per topic), so a page
     loads the index and only the topic file an article needs. When no
     manifest is present, the loader falls back to the single-file
     sample data exactly as before. */
  function loadSplitManifest() {
    return fetchJson(BASE + "data/index.json").catch(function () { return null; });
  }
  function loadEntry(slug) {
    return loadData().then(function (data) {
      var slim = data.bySlug[slug];
      if (!slim || !splitManifest) return slim || null;
      if (slim.statement) return slim;
      var topic = (splitManifest.topics || []).filter(function (t) {
        return t.name === slim.topic;
      })[0];
      if (!topic) return slim;
      if (!topicCache[topic.file]) {
        topicCache[topic.file] = fetchJson(BASE + "data/" + topic.file)
          .then(function (payload) {
            var full = {};
            asArray(payload, ["entries"]).forEach(function (e) {
              full[e.slug] = normaliseEntry(e);
            });
            return full;
          });
      }
      return topicCache[topic.file].then(function (full) {
        return full[slug] || slim;
      });
    });
  }
  function loadData() {
    if (cache) return cache;
    cache = loadSplitManifest().then(function (manifest) {
      splitManifest = manifest;
      if (manifest) {
        return Promise.all([
          loadFile(manifest.files.search_index),
          loadFile(manifest.files.modules), loadFile(manifest.files.coverage),
          loadFile(manifest.files.graph), loadFile(manifest.files.concepts)
        ]).then(function (parts) {
          return { entriesRaw: parts[0], modulesRaw: parts[1],
                   coverage: parts[2] || {}, graphRaw: parts[3],
                   conceptsRaw: parts[4], manifest: manifest };
        });
      }
      return Promise.all([
        loadFile("entries.json"), loadFile("module-entries.json"),
        loadFile("coverage.json"), loadFile("graph.json"), loadFile("concepts.json")
      ]).then(function (parts) {
        return { entriesRaw: parts[0], modulesRaw: parts[1],
                 coverage: parts[2] || {}, graphRaw: parts[3],
                 conceptsRaw: parts[4], manifest: null };
      });
    }).then(function (loaded) {
      var entriesRaw = loaded.entriesRaw, modulesRaw = loaded.modulesRaw,
          coverage = loaded.coverage, graphRaw = loaded.graphRaw,
          conceptsRaw = loaded.conceptsRaw, manifest = loaded.manifest;

      var entries = asArray(entriesRaw, ["entries", "items", "statements"]).map(normaliseEntry);
      var bySlug = {};
      entries.forEach(function (e) { bySlug[e.slug] = e; });
      /* Rebuild dependents if the producer left them empty. */
      entries.forEach(function (e) {
        e.dependencies.forEach(function (d) {
          if (bySlug[d] && bySlug[d].dependents.indexOf(e.slug) < 0) bySlug[d].dependents.push(e.slug);
        });
      });

      var modules = asArray(modulesRaw, ["modules", "items"]).map(function (m) {
        m = Object.assign({}, m);
        m.name = m.name || m.module || m.title || "";
        m.slug = m.slug || slugify(m.name);
        m.title = m.title || m.name.split(".").pop() || m.name;
        m.entries = asArray(m.entries || m.declaration_slugs, []).map(function (x) {
          return typeof x === "string" ? x : (x.slug || slugify(x.name || ""));
        }).filter(Boolean);
        if (!m.entries.length) {
          m.entries = entries.filter(function (e) { return e.module === m.name; })
                             .map(function (e) { return e.slug; });
        }
        m.description = m.description || m.explanation || "";
        m.figures = normaliseFigures(m.figures);
        if (!m.topic) {
          var first = bySlug[m.entries[0]];
          m.topic = first ? first.topic : "Unclassified";
        }
        return m;
      });
      if (!modules.length && entries.length) { /* derive modules from entries */
        var seen = {};
        entries.forEach(function (e) {
          if (!e.module || seen[e.module]) return;
          seen[e.module] = true;
          modules.push({ name: e.module, slug: slugify(e.module),
            title: e.module.split(".").pop(), topic: e.topic, description: "",
            entries: entries.filter(function (x) { return x.module === e.module; })
                            .map(function (x) { return x.slug; }) });
        });
      }

      var concepts = asArray(conceptsRaw, ["concepts", "items"]).map(function (c) {
        c = Object.assign({}, c);
        c.figures = normaliseFigures(c.figures);
        return c;
      });
      var counts = Object.assign({}, (entriesRaw && entriesRaw.counts) || {},
                                     coverage.counts || {},
                                     (manifest && manifest.counts) || {});
      if (coverage.totals) {
        if (counts.modules == null) counts.modules = coverage.totals.modules;
        if (counts.entries == null) counts.entries = coverage.totals.declarations;
        if (counts.proved == null) counts.proved = coverage.totals.proved;
        if (counts.stub == null) counts.stub = coverage.totals.stubs;
        if (counts.open == null) counts.open = coverage.totals.open;
      }
      /* Exact counts: prefer producer counts, else count what we loaded. */
      function pick() {
        for (var i = 0; i < arguments.length; i++) {
          if (typeof counts[arguments[i]] === "number") return counts[arguments[i]];
        }
        return null;
      }
      var exact = {
        modules: pick("modules", "module_count"),
        entries: pick("entries", "statements", "total", "entry_count"),
        proved: pick("proved", "proven"),
        stub: pick("stub", "stubs"),
        open: pick("open"),
        topics: pick("topics", "topic_count")
      };
      if (exact.modules == null) exact.modules = modules.length;
      if (exact.entries == null) exact.entries = entries.length;
      ["proved", "stub", "open"].forEach(function (s) {
        if (exact[s] == null) exact[s] = entries.filter(function (e) { return e.status === s; }).length;
      });
      if (exact.topics == null) {
        exact.topics = new Set(entries.map(function (e) { return e.topic; })).size;
      }

      var topics = asArray(coverage, ["topics"]);
      if (!topics.length && manifest && manifest.topics) {
        topics = manifest.topics.map(function (t) {
          return { name: t.name, description: "", entries: t.entries };
        });
      }
      if (!topics.length && coverage.per_topic) {
        topics = Object.keys(coverage.per_topic).sort().map(function (t) {
          return { name: t, description: "",
                   entries: coverage.per_topic[t].declarations };
        });
      }
      if (!topics.length) {
        var tmap = {};
        entries.forEach(function (e) { tmap[e.topic] = (tmap[e.topic] || 0) + 1; });
        topics = Object.keys(tmap).sort().map(function (t) {
          return { name: t, description: "", entries: tmap[t] };
        });
      }

      var graph = null;
      if (graphRaw && Array.isArray(graphRaw.nodes)) {
        graph = { level: graphRaw.level || "declaration",
                  nodes: graphRaw.level === "module"
                    ? graphRaw.nodes.map(function (n) {
                        return Object.assign({}, n, {
                          title: n.title || n.name, module: n.module || n.name,
                          kind: n.kind || "module", status: n.status || "",
                          provenance_label: provenanceOf(n),
                          aliases: [], authors: [], citations: [],
                          figures: [], dependencies: [], dependents: [],
                          search_text: "" });
                      })
                    : graphRaw.nodes.map(normaliseEntry),
                  edges: asArray(graphRaw, ["edges", "links"]) };
      } else {
        graph = { nodes: entries,
                  edges: entries.reduce(function (acc, e) {
                    e.dependencies.forEach(function (d) {
                      if (bySlug[d]) acc.push({ source: d, target: e.slug });
                    });
                    return acc;
                  }, []) };
      }

      var pinned = (coverage.pinned_commit || (entriesRaw && entriesRaw.pinned_commit) ||
                    (modulesRaw && modulesRaw.pinned_commit) || "");
      var sample = !!(coverage.sample || (entriesRaw && entriesRaw.sample));
      return { entries: entries, bySlug: bySlug, modules: modules, concepts: concepts,
               counts: exact, topics: topics, graph: graph,
               pinnedCommit: pinned, sample: sample, coverage: coverage,
               manifest: manifest };
    });
    return cache;
  }

  /* ---------- search ---------- */
  /* The index covers everything a reader might type: title, Lean name,
     aliases, authors, module, topic, status, provenance (wire value and
     plain label), docstring, statement, explanation, citations, and the
     producer-built search_text when supplied. */
  function searchIndex(data) {
    var idx = [];
    data.entries.forEach(function (e) {
      idx.push({ title: e.title, type: "entry", slug: e.slug,
                 status: e.status, provenance: e.provenance_label,
                 aliases: e.aliases, authors: e.authors,
                 meta: e.kind + " · " + e.module + " · " + e.status + " · " +
                       provenanceText(e.provenance_label),
                 url: articleUrl(e.slug),
                 hay: [e.title, e.name, e.slug, e.kind, e.module, e.topic, e.status,
                       e.provenance_label, provenanceText(e.provenance_label),
                       e.provenance_note, e.aliases.join(" "), e.authors.join(" "),
                       e.citations.map(citationText).join(" "),
                       e.docstring || "", e.statement || "", e.explanation,
                       e.what_it_is, e.what_it_does, e.search_text,
                       e.figures.map(function (f) {
                         return f.title + " " + f.caption + " " + f.alt_text;
                       }).join(" ")]
                      .join(" ").toLowerCase() });
    });
    data.modules.forEach(function (m) {
      idx.push({ title: m.name, type: "module", status: "", provenance: "",
                 aliases: [], authors: [],
                 meta: "module · " + (m.topic || ""),
                 url: moduleUrl(m.name),
                 hay: [m.name, m.title, m.topic, m.description,
                       (m.figures || []).map(function (f) {
                         return f.title + " " + f.caption;
                       }).join(" ")].join(" ").toLowerCase() });
    });
    data.concepts.forEach(function (c) {
      idx.push({ title: c.title, type: "concept", status: "", provenance: "",
                 aliases: stringList(c.aliases), authors: stringList(c.authors),
                 meta: "concept", url: conceptUrl(c),
                 hay: [c.title, c.summary, stringList(c.aliases).join(" "),
                       stringList(c.authors).join(" "),
                       (Array.isArray(c.body) ? c.body.join(" ") : ""),
                       (c.figures || []).map(function (f) {
                         return f.title + " " + f.caption + " " + f.alt_text;
                       }).join(" ")]
                      .join(" ").toLowerCase() });
    });
    return idx;
  }
  function runSearch(idx, q, limit) {
    q = q.trim().toLowerCase();
    if (!q) return [];
    var terms = q.split(/\s+/);
    return idx.map(function (item) {
      var score = 0;
      var title = item.title.toLowerCase();
      var aliases = (item.aliases || []).map(function (a) { return a.toLowerCase(); });
      var authors = (item.authors || []).join(" ").toLowerCase();
      if (aliases.indexOf(q) >= 0) score += 10;
      terms.forEach(function (t) {
        if (title.indexOf(t) === 0) score += 5;
        else if (aliases.some(function (a) { return a === t || a.indexOf(t) === 0; })) score += 4;
        else if (title.indexOf(t) >= 0) score += 3;
        else if (authors.indexOf(t) >= 0) score += 2;
        else if (item.hay.indexOf(t) >= 0) score += 1;
        else score -= 100;
      });
      return { item: item, score: score };
    }).filter(function (r) { return r.score > 0; })
      .sort(function (a, b) { return b.score - a.score; })
      .slice(0, limit || 10).map(function (r) { return r.item; });
  }
  /* Status / provenance filters for search results. A filter only matches
     entries carrying that value, so modules and concepts drop out when a
     filter is set (they have no status or provenance of their own). */
  function filterSearchResults(results, filters) {
    filters = filters || {};
    return results.filter(function (r) {
      return (!filters.status || r.status === filters.status) &&
             (!filters.provenance || r.provenance === filters.provenance);
    });
  }
  function provenanceCounts(entries) {
    var counts = {};
    PROVENANCE_ORDER.forEach(function (l) { counts[l] = 0; });
    entries.forEach(function (e) { counts[provenanceOf(e)]++; });
    return counts;
  }

  function wireHeaderSearch() {
    var input = document.getElementById("site-search");
    var box = document.getElementById("search-results");
    if (!input || !box) return;
    var idx = null, active = -1, results = [];
    loadData().then(function (data) { idx = searchIndex(data); });

    function close() { box.hidden = true; active = -1; input.setAttribute("aria-expanded", "false"); }
    function render() {
      if (!results.length) {
        box.innerHTML = '<div class="r-empty">No matches. Press Enter for the full search page.</div>';
      } else {
        box.innerHTML = results.map(function (r, i) {
          return '<a role="option" id="sr-' + i + '" href="' + esc(r.url) + '"' +
                 (i === active ? ' class="active" aria-selected="true"' : "") + ">" +
                 '<span class="r-title">' + esc(r.title) + '</span><br>' +
                 '<span class="r-meta">' + esc(r.meta) + "</span></a>";
        }).join("");
      }
      box.hidden = false;
      input.setAttribute("aria-expanded", "true");
      if (active >= 0) input.setAttribute("aria-activedescendant", "sr-" + active);
      else input.removeAttribute("aria-activedescendant");
    }
    input.addEventListener("input", function () {
      active = -1;
      if (!idx || !input.value.trim()) { close(); return; }
      results = runSearch(idx, input.value, 8);
      render();
    });
    input.addEventListener("keydown", function (ev) {
      if (ev.key === "ArrowDown" || ev.key === "ArrowUp") {
        ev.preventDefault();
        if (box.hidden && idx && input.value.trim()) { results = runSearch(idx, input.value, 8); }
        active = ev.key === "ArrowDown"
          ? Math.min(active + 1, results.length - 1)
          : Math.max(active - 1, -1);
        render();
      } else if (ev.key === "Enter") {
        ev.preventDefault();
        if (active >= 0 && results[active]) location.href = results[active].url;
        else if (input.value.trim()) {
          location.href = BASE + "search.html?q=" + encodeURIComponent(input.value.trim());
        }
      } else if (ev.key === "Escape") { close(); input.blur(); }
    });
    document.addEventListener("click", function (ev) {
      if (!box.contains(ev.target) && ev.target !== input) close();
    });
    document.addEventListener("keydown", function (ev) {
      var tag = (document.activeElement || {}).tagName;
      if (ev.key === "/" && tag !== "INPUT" && tag !== "TEXTAREA" && tag !== "SELECT") {
        ev.preventDefault(); input.focus(); input.select();
      }
    });
  }

  function fillChrome(data) {
    document.querySelectorAll("[data-pinned-commit]").forEach(function (el) {
      el.textContent = data.pinnedCommit || "not pinned in data";
    });
    document.querySelectorAll("[data-sample-notice]").forEach(function (el) {
      el.hidden = !data.sample;
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    wireHeaderSearch();
    loadData().then(fillChrome).catch(function () {});
  });

  window.GPPWiki = { base: BASE, esc: esc, slugify: slugify, badge: badge,
    provenanceBadge: provenanceBadge, provenanceText: provenanceText,
    provenanceOf: provenanceOf, provenanceCounts: provenanceCounts,
    PROVENANCE_LABELS: PROVENANCE_LABELS, PROVENANCE_ORDER: PROVENANCE_ORDER,
    citationHtml: citationHtml, citationText: citationText,
    figuresHtml: figuresHtml, normaliseFigures: normaliseFigures,
    explanationParts: explanationParts,
    articleUrl: articleUrl, moduleUrl: moduleUrl, conceptUrl: conceptUrl,
    loadData: loadData, loadEntry: loadEntry,
    searchIndex: searchIndex, runSearch: runSearch,
    filterSearchResults: filterSearchResults,
    statusOf: statusOf };
})();
