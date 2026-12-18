/* Home: exact counts, topic index, modules, concepts — all from data/. */
(function () {
  "use strict";
  var G = window.GPPWiki;
  function fmt(n) { return Number(n).toLocaleString("en-CA"); }
  G.loadData().then(function (data) {
    document.querySelectorAll("[data-count]").forEach(function (el) {
      var k = el.getAttribute("data-count");
      if (typeof data.counts[k] === "number") el.textContent = fmt(data.counts[k]);
    });

    var provEl = document.getElementById("provenance-index");
    if (provEl) {
      var provCounts = G.provenanceCounts(data.entries);
      provEl.innerHTML = G.PROVENANCE_ORDER.map(function (l) {
        return '<article class="card"><h3><a href="search.html?provenance=' +
          encodeURIComponent(l) + '">' + G.esc(G.provenanceText(l)) + "</a></h3>" +
          '<p class="meta"><span class="mono">' + G.esc(l) + "</span> · " +
          fmt(provCounts[l]) + (provCounts[l] === 1 ? " entry" : " entries") +
          "</p></article>";
      }).join("");
    }

    var topicsEl = document.getElementById("topic-index");
    if (topicsEl) {
      topicsEl.innerHTML = data.topics.map(function (t) {
        var n = typeof t.entries === "number" ? t.entries
          : data.entries.filter(function (e) { return e.topic === t.name; }).length;
        return '<article class="card"><h3><a href="search.html?topic=' +
          encodeURIComponent(t.name) + '">' + G.esc(t.name) + "</a></h3>" +
          (t.description ? "<p>" + G.esc(t.description) + "</p>" : "") +
          '<p class="meta">' + fmt(n) + " entries</p></article>";
      }).join("");
    }

    var modEl = document.getElementById("module-index");
    if (modEl) {
      modEl.innerHTML = data.modules.map(function (m) {
        return '<article class="card"><h3><a class="mono" href="' + G.moduleUrl(m.name) + '">' +
          G.esc(m.name) + "</a></h3>" +
          (m.description ? "<p>" + G.esc(m.description) + "</p>" : "") +
          '<p class="meta">' + G.esc(m.topic || "") + " · " + m.entries.length + " entries</p></article>";
      }).join("");
    }

    var conEl = document.getElementById("concept-index");
    if (conEl) {
      conEl.innerHTML = data.concepts.map(function (c) {
        return '<article class="card"><h3><a href="' + G.conceptUrl(c) + '">' + G.esc(c.title) +
          "</a></h3><p>" + G.esc(c.summary || "") + '</p><p class="meta">Concept article</p></article>';
      }).join("");
    }
  }).catch(function (err) {
    var el = document.getElementById("topic-index");
    if (el) el.innerHTML = '<div class="error">Data failed to load (' + G.esc(err.message) +
      "). The site must be served over HTTP, as README.md describes.</div>";
  });
})();
