/* Module article (module.html?name=…) and module index (no name). */
(function () {
  "use strict";
  var G = window.GPPWiki, root = document.getElementById("module-root");
  var name = new URLSearchParams(location.search).get("name");

  G.loadData().then(function (data) {
    if (!name) {
      document.title = "Modules — GPPWiki";
      root.innerHTML = '<p class="eyebrow">Encyclopedia</p><h1>Modules</h1>' +
        '<p class="lede">' + data.modules.length + " modules in the loaded data.</p>" +
        '<div class="grid">' + data.modules.map(function (m) {
          return '<article class="card"><h3><a class="mono" href="' + G.moduleUrl(m.name) + '">' +
            G.esc(m.name) + "</a></h3>" + (m.description ? "<p>" + G.esc(m.description) + "</p>" : "") +
            '<p class="meta">' + G.esc(m.topic || "") + " · " + m.entries.length + " entries</p></article>";
        }).join("") + "</div>";
      return;
    }
    var m = data.modules.filter(function (x) { return x.name === name; })[0];
    if (!m) {
      root.innerHTML = '<div class="error"><h1>Module not found</h1><p>No module ' +
        '<span class="mono">' + G.esc(name) + '</span> in the loaded data.</p>' +
        '<p><a class="btn" href="module.html">Browse all modules</a></p></div>';
      return;
    }
    document.title = m.name + " — GPPWiki";
    var entries = m.entries.map(function (s) { return data.bySlug[s]; }).filter(Boolean);
    var byStatus = { proved: 0, stub: 0, open: 0, definition: 0 };
    entries.forEach(function (e) { byStatus[e.status]++; });
    var depsOut = {}, depsIn = {};
    (m.imports || []).forEach(function (name) {
      var other = typeof name === "string" ? name : name.module;
      if (other && other !== m.name) depsOut[other] = true;
    });
    data.modules.forEach(function (other) {
      (other.imports || []).forEach(function (name) {
        var imported = typeof name === "string" ? name : name.module;
        if (imported === m.name && other.name !== m.name) depsIn[other.name] = true;
      });
    });
    entries.forEach(function (e) {
      (e.dependencies || []).forEach(function (d) {
        var o = data.bySlug[d];
        if (o && o.module !== m.name) depsOut[o.module] = true;
      });
      (e.dependents || []).forEach(function (d) {
        var o = data.bySlug[d];
        if (o && o.module !== m.name) depsIn[o.module] = true;
      });
    });
    function modChips(obj, empty) {
      var keys = Object.keys(obj).sort();
      return keys.length
        ? keys.map(function (k) {
            return '<a class="chip mono" href="' + G.moduleUrl(k) + '">' + G.esc(k) + "</a>";
          }).join("")
        : '<span class="muted">' + empty + "</span>";
    }
    root.innerHTML =
      '<nav class="crumbs"><a href="index.html">GPPWiki</a> / <a href="module.html">Modules</a></nav>' +
      '<div class="article-head"><p class="eyebrow">Module · ' + G.esc(m.topic || "") + "</p>" +
      '<h1 class="mono" style="font-size:clamp(24px,4vw,40px)">' + G.esc(m.name) + "</h1>" +
      (m.description ? '<p class="lede">' + G.esc(m.description) + "</p>" : "") + "</div>" +
      '<div class="counts">' +
      '<div class="count"><div class="n">' + entries.length + '</div><div class="l">Entries</div></div>' +
      '<div class="count"><div class="n">' + byStatus.proved + '</div><div class="l">Proved</div></div>' +
      '<div class="count"><div class="n">' + byStatus.stub + '</div><div class="l">Stubs</div></div>' +
      '<div class="count"><div class="n">' + byStatus.open + '</div><div class="l">Open</div></div>' +
      '<div class="count"><div class="n">' + byStatus.definition + '</div><div class="l">Definitions</div></div></div>' +
      (m.explanation ? '<h2>Explanation</h2><p>' + G.esc(m.explanation) + '</p>' : '') +
      (m.why_it_matters ? '<h2>Why it matters</h2><p>' + G.esc(m.why_it_matters) + '</p>' : '') +
      '<div class="meta-grid"><div><div class="k">Pinned commit</div><span class="mono">' +
      G.esc(m.pinned_commit || data.pinnedCommit || "not pinned in data") + "</span></div>" +
      '<div><div class="k">Source</div>' + (m.source_url
        ? '<a href="' + G.esc(m.source_url) + '" rel="noopener">View source</a>' : "—") + "</div></div>" +
      G.figuresHtml(m) + "<h2>Entries in this module</h2>" +
      '<table><thead><tr><th>Entry</th><th>Kind</th><th>Provenance</th><th>Status</th></tr></thead><tbody>' +
      entries.map(function (e) {
        return '<tr><td><a href="' + G.articleUrl(e.slug) + '">' + G.esc(e.title) + "</a>" +
          '<br><span class="mono small muted">' + G.esc(e.name) + "</span></td><td>" +
          G.esc(e.kind) + "</td><td>" + G.provenanceBadge(e) + "</td><td>" +
          G.badge(e.status) + "</td></tr>";
      }).join("") + "</tbody></table>" +
      '<div class="two-col"><section><h2>Depends on modules</h2><p>' +
      modChips(depsOut, "No cross-module dependencies are recorded.") +
      '</p></section><section><h2>Used by modules</h2><p>' +
      modChips(depsIn, "No cross-module dependents are recorded.") + "</p></section></div>";
  }).catch(function (err) {
    root.innerHTML = '<div class="error"><h1>Data failed to load</h1><p>' + G.esc(err.message) + "</p></div>";
  });
})();
