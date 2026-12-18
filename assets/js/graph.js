/* Dependency web explorer: dependency-free force layout on canvas.
   Filter by topic / module / status / provenance, drag nodes, scroll to zoom, drag
   background to pan, click a node to open its article. A keyboard-navigable
   list of the visible nodes sits below the canvas. */
(function () {
  "use strict";
  var G = window.GPPWiki;
  var canvas = document.getElementById("graph-canvas");
  var tip = document.getElementById("graph-tip");
  var focusSlug = new URLSearchParams(location.search).get("focus");

  G.loadData().then(function (data) {
    var topicSel = document.getElementById("g-topic");
    var moduleSel = document.getElementById("g-module");
    var statusSel = document.getElementById("g-status");
    var provSel = document.getElementById("g-provenance");
    if (provSel) {
      var provCounts = G.provenanceCounts(data.entries);
      G.PROVENANCE_ORDER.forEach(function (l) {
        provSel.insertAdjacentHTML("beforeend", '<option value="' + l + '">' +
          G.esc(G.provenanceText(l)) + " (" + provCounts[l] + ")</option>");
      });
    }
    data.topics.forEach(function (t) {
      topicSel.insertAdjacentHTML("beforeend", "<option>" + G.esc(t.name) + "</option>");
    });
    data.modules.forEach(function (m) {
      moduleSel.insertAdjacentHTML("beforeend", "<option>" + G.esc(m.name) + "</option>");
    });

    var allNodes = data.graph.nodes.map(function (n, i) {
      var angle = (i / Math.max(1, data.graph.nodes.length)) * Math.PI * 2;
      var entry = data.bySlug[n.slug];
      return Object.assign({}, n, {
        provenance_label: (entry && entry.provenance_label) || n.provenance_label,
        x: Math.cos(angle) * 260 + (Math.random() - 0.5) * 40,
        y: Math.sin(angle) * 260 + (Math.random() - 0.5) * 40,
        vx: 0, vy: 0, r: 7
      });
    });
    var bySlug = {};
    allNodes.forEach(function (n) { bySlug[n.slug] = n; });
    var degree = {};
    data.graph.edges.forEach(function (e) {
      degree[e.source] = (degree[e.source] || 0) + 1;
      degree[e.target] = (degree[e.target] || 0) + 1;
    });
    allNodes.forEach(function (n) { n.r = 5 + Math.min(9, (degree[n.slug] || 0) * 1.4); });

    var nodes = allNodes, edges = data.graph.edges;
    var view = { x: 0, y: 0, k: 1 };
    var hover = null, dragNode = null, panning = null, moved = false;
    var reducedMotion = window.matchMedia &&
      window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var alpha = reducedMotion ? 0 : 1;

    function applyFilters() {
      var t = topicSel.value, m = moduleSel.value, s = statusSel.value;
      var pv = provSel ? provSel.value : "";
      nodes = allNodes.filter(function (n) {
        return (!t || n.topic === t) && (!m || n.module === m) && (!s || n.status === s) &&
               (!pv || n.provenance_label === pv);
      });
      var visible = {};
      nodes.forEach(function (n) { visible[n.slug] = true; });
      edges = data.graph.edges.filter(function (e) { return visible[e.source] && visible[e.target]; });
      alpha = reducedMotion ? 0 : 1;
      document.getElementById("graph-count").textContent =
        nodes.length + " nodes · " + edges.length + " dependency edges";
      var list = document.getElementById("graph-node-list");
      list.innerHTML = nodes.slice().sort(function (a, b) { return a.title.localeCompare(b.title); })
        .map(function (n) {
          var isModule = data.graph.level === "module";
          return '<li><a class="t" href="' +
            (isModule ? G.moduleUrl(n.module) : G.articleUrl(n.slug)) + '">' +
            G.esc(n.title) + "</a>" +
            '<span class="m">' + G.esc(n.module) + " · " + G.esc(n.topic) +
            (isModule ? " · " + (n.entries || 0) + " entries" : "") + "</span>" +
            (n.provenance_label ? G.provenanceBadge(n) : "") +
            (n.status ? G.badge(n.status) : "") + "</li>";
        }).join("") || '<li class="muted">No nodes match the filters.</li>';
    }
    [topicSel, moduleSel, statusSel, provSel].forEach(function (sel) {
      if (!sel) return;
      sel.addEventListener("change", applyFilters);
    });
    document.getElementById("g-reset").addEventListener("click", function () {
      topicSel.value = moduleSel.value = statusSel.value = "";
      if (provSel) provSel.value = "";
      view = { x: 0, y: 0, k: 1 };
      applyFilters();
    });

    function resize() {
      var rect = canvas.getBoundingClientRect();
      var dpr = window.devicePixelRatio || 1;
      canvas.width = Math.max(300, rect.width) * dpr;
      canvas.height = Math.max(300, rect.height) * dpr;
    }
    window.addEventListener("resize", resize);
    resize();
    applyFilters();
    if (focusSlug && bySlug[focusSlug]) hover = bySlug[focusSlug];

    function step() {
      if (alpha > 0.015) {
        var i, j, a, b, dx, dy, d2, d, f;
        for (i = 0; i < nodes.length; i++) {
          a = nodes[i];
          for (j = i + 1; j < nodes.length; j++) {
            b = nodes[j]; dx = a.x - b.x; dy = a.y - b.y;
            d2 = dx * dx + dy * dy + 40; d = Math.sqrt(d2);
            f = (5200 / d2) * alpha;
            a.vx += (dx / d) * f; a.vy += (dy / d) * f;
            b.vx -= (dx / d) * f; b.vy -= (dy / d) * f;
          }
          a.vx += -a.x * 0.0016 * alpha; a.vy += -a.y * 0.0016 * alpha;
        }
        edges.forEach(function (e) {
          var s = bySlug[e.source], t = bySlug[e.target];
          if (!s || !t) return;
          dx = t.x - s.x; dy = t.y - s.y; d = Math.sqrt(dx * dx + dy * dy) || 1;
          f = (d - 130) * 0.012 * alpha;
          s.vx += (dx / d) * f; s.vy += (dy / d) * f;
          t.vx -= (dx / d) * f; t.vy -= (dy / d) * f;
        });
        nodes.forEach(function (n) {
          if (n === dragNode) { n.vx = n.vy = 0; return; }
          n.vx *= 0.82; n.vy *= 0.82; n.x += n.vx; n.y += n.vy;
        });
        alpha *= 0.985;
      }
      draw();
      requestAnimationFrame(step);
    }

    function draw() {
      var ctx = canvas.getContext("2d");
      var dpr = window.devicePixelRatio || 1;
      var W = canvas.width / dpr, H = canvas.height / dpr;
      var styles = getComputedStyle(document.documentElement);
      var text = styles.getPropertyValue("--text").trim();
      var muted = styles.getPropertyValue("--muted").trim();
      var border = styles.getPropertyValue("--border-strong").trim();
      var surface = styles.getPropertyValue("--surface").trim();
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, W, H);
      ctx.translate(W / 2 + view.x, H / 2 + view.y);
      ctx.scale(view.k, view.k);

      var neighbours = {};
      if (hover) {
        neighbours[hover.slug] = true;
        edges.forEach(function (e) {
          if (e.source === hover.slug) neighbours[e.target] = true;
          if (e.target === hover.slug) neighbours[e.source] = true;
        });
      }
      edges.forEach(function (e) {
        var s = bySlug[e.source], t = bySlug[e.target];
        if (!s || !t) return;
        var hot = hover && (e.source === hover.slug || e.target === hover.slug);
        ctx.strokeStyle = hot ? "#D99A16" : border;
        ctx.globalAlpha = hover && !hot ? 0.25 : 0.85;
        ctx.lineWidth = (hot ? 1.8 : 1) / view.k;
        ctx.beginPath(); ctx.moveTo(s.x, s.y); ctx.lineTo(t.x, t.y); ctx.stroke();
        /* arrowhead toward the dependent */
        var ang = Math.atan2(t.y - s.y, t.x - s.x);
        var ax = t.x - Math.cos(ang) * (t.r + 2), ay = t.y - Math.sin(ang) * (t.r + 2);
        ctx.beginPath();
        ctx.moveTo(ax, ay);
        ctx.lineTo(ax - Math.cos(ang - 0.42) * 8, ay - Math.sin(ang - 0.42) * 8);
        ctx.lineTo(ax - Math.cos(ang + 0.42) * 8, ay - Math.sin(ang + 0.42) * 8);
        ctx.closePath(); ctx.fillStyle = hot ? "#D99A16" : border; ctx.fill();
      });
      ctx.globalAlpha = 1;
      nodes.forEach(function (n) {
        var dim = hover && !neighbours[n.slug];
        ctx.globalAlpha = dim ? 0.3 : 1;
        ctx.beginPath(); ctx.arc(n.x, n.y, n.r, 0, Math.PI * 2);
        ctx.fillStyle = n.status === "proved" ? "#D99A16" : surface;
        ctx.fill();
        ctx.strokeStyle = "#D99A16";
        ctx.lineWidth = (n === hover ? 2.6 : 1.5) / view.k;
        if (n.status === "open") ctx.setLineDash([3 / view.k, 3 / view.k]);
        ctx.stroke(); ctx.setLineDash([]);
        if (view.k > 0.62 || n === hover || (hover && neighbours[n.slug])) {
          ctx.fillStyle = n === hover ? text : muted;
          ctx.font = (n === hover ? "600 " : "") + (12 / Math.max(view.k, 0.8)) +
                     "px -apple-system, 'Segoe UI', sans-serif";
          ctx.textAlign = "center";
          ctx.fillText(n.title, n.x, n.y - n.r - 6 / view.k);
        }
      });
      ctx.globalAlpha = 1;
    }

    function toWorld(ev) {
      var rect = canvas.getBoundingClientRect();
      return {
        x: (ev.clientX - rect.left - rect.width / 2 - view.x) / view.k,
        y: (ev.clientY - rect.top - rect.height / 2 - view.y) / view.k
      };
    }
    function pick(ev) {
      var p = toWorld(ev), best = null, bestD = 1e9;
      nodes.forEach(function (n) {
        var d = Math.hypot(n.x - p.x, n.y - p.y);
        if (d < Math.max(n.r + 5, 13 / view.k) && d < bestD) { best = n; bestD = d; }
      });
      return best;
    }
    canvas.addEventListener("pointermove", function (ev) {
      if (dragNode) {
        var p = toWorld(ev); dragNode.x = p.x; dragNode.y = p.y;
        moved = true; if (!reducedMotion) alpha = Math.max(alpha, 0.25); return;
      }
      if (panning) {
        view.x += ev.clientX - panning.x; view.y += ev.clientY - panning.y;
        panning = { x: ev.clientX, y: ev.clientY }; moved = true; return;
      }
      hover = pick(ev);
      canvas.style.cursor = hover ? "pointer" : "grab";
      if (hover) {
        tip.hidden = false;
        tip.style.left = (ev.clientX + 16) + "px";
        tip.style.top = (ev.clientY + 16) + "px";
        tip.innerHTML = "<strong>" + G.esc(hover.title) + "</strong><br>" +
          G.esc(hover.kind) + (hover.status ? " · " + G.esc(hover.status) : "") + "<br>" +
          '<span class="mono">' + G.esc(hover.module) + "</span><br>The reader can click this node to open the article.";
      } else tip.hidden = true;
    });
    canvas.addEventListener("pointerdown", function (ev) {
      moved = false;
      var n = pick(ev);
      if (n) { dragNode = n; hover = n; }
      else panning = { x: ev.clientX, y: ev.clientY };
      canvas.setPointerCapture(ev.pointerId);
    });
    canvas.addEventListener("pointerup", function (ev) {
      var n = pick(ev);
      if (dragNode && !moved && n === dragNode) {
        location.href = data.graph.level === "module"
          ? G.moduleUrl(n.module) : G.articleUrl(n.slug);
      }
      dragNode = null; panning = null;
    });
    canvas.addEventListener("pointerleave", function () { tip.hidden = true; });
    canvas.addEventListener("wheel", function (ev) {
      ev.preventDefault();
      view.k = Math.min(3.2, Math.max(0.28, view.k * (ev.deltaY < 0 ? 1.12 : 0.89)));
    }, { passive: false });

    requestAnimationFrame(step);
  }).catch(function (err) {
    document.getElementById("graph-count").textContent = "Data failed to load: " + err.message;
  });
})();
