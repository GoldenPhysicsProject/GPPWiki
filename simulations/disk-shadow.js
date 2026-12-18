/* Disk and shadow explorer. All numbers come from sim-core.js. */
(function () {
  "use strict";
  var UI = window.GppSimUI;
  var state = { sigma: GppSim.DISK_RANGES.sigma.initial, t: GppSim.DISK_RANGES.t.initial };

  var sCanvas = document.getElementById("s-plane");
  var wCanvas = document.getElementById("w-plane");
  var verdict = document.getElementById("disk-verdict");
  var quartetBody = document.getElementById("quartet-body");

  var sigmaControl = UI.bindControl(
    document.getElementById("sigma-range"), document.getElementById("sigma-number"),
    function (value) { state.sigma = value; render(); });
  var tControl = UI.bindControl(
    document.getElementById("t-range"), document.getElementById("t-number"),
    function (value) { state.t = value; render(); });

  /* s-plane geometry: sigma in [-0.5, 1.5] across, t in [-10, 10] up.
   * The vertical scale is therefore compressed relative to the horizontal
   * scale, and the panel note on the page states that plainly. */
  function sToXY(width, height, sigma, t) {
    var pad = 34;
    return {
      x: pad + ((sigma + 0.5) / 2) * (width - 2 * pad),
      y: height / 2 - (t / 10) * (height / 2 - pad)
    };
  }
  function xyToS(width, height, x, y) {
    var pad = 34;
    return {
      sigma: GppSim.clamp(((x - pad) / (width - 2 * pad)) * 2 - 0.5, -0.5, 1.5),
      t: GppSim.clamp(((height / 2 - y) / (height / 2 - pad)) * 10, -10, 10)
    };
  }

  function drawSPlane(quartet) {
    var view = UI.prepare(sCanvas);
    var ctx = view.ctx, W = view.width, H = view.height, c = view.colors;
    var sigma, t, p;
    for (sigma = -0.5; sigma <= 1.5001; sigma += 0.25) {
      p = sToXY(W, H, sigma, 0);
      UI.line(ctx, p.x, 18, p.x, H - 18, c.border, 1);
      UI.label(ctx, UI.fmt(sigma, 2), p.x, H - 10, c, "center");
    }
    for (t = -10; t <= 10; t += 5) {
      p = sToXY(W, H, 0, t);
      UI.line(ctx, 18, p.y, W - 18, p.y, c.border, 1);
      UI.label(ctx, "t=" + t, 20, p.y - 9, c, "left");
    }
    /* The critical line is the gold line, and it is also labelled. */
    var top = sToXY(W, H, 0.5, 10), bottom = sToXY(W, H, 0.5, -10);
    UI.line(ctx, top.x, top.y, bottom.x, bottom.y, c.gold, 2);
    UI.label(ctx, "Re s = 1/2", top.x + 6, 26, c, "left");
    var zero = sToXY(W, H, 0, 0), one = sToXY(W, H, 1, 0);
    UI.point(ctx, zero.x, zero.y, 3, null, c.muted);
    UI.label(ctx, "0", zero.x - 4, zero.y + 14, c, "right");
    UI.point(ctx, one.x, one.y, 3, null, c.muted);
    UI.label(ctx, "1 (pole of w)", one.x + 6, one.y + 14, c, "left");
    quartet.forEach(function (member, index) {
      var q = sToXY(W, H, member.sigma, member.t);
      if (index === 0) {
        UI.point(ctx, q.x, q.y, 6, c.text, c.gold);
        UI.label(ctx, "s", q.x + 10, q.y - 10, c, "left");
      } else {
        UI.point(ctx, q.x, q.y, 4.5, null, c.text);
        UI.label(ctx, member.label, q.x + 8, q.y - 9, c, "left");
      }
    });
  }

  /* w-plane geometry: one unit is 36 percent of the half-width, so the
   * unit circle is drawn at its true relative size and points with
   * |w| above about 1.3 fall outside the panel. Such a point is marked
   * at the panel edge in its true direction, and the readout table still
   * gives its exact value. */
  function drawWPlane(quartet) {
    var view = UI.prepare(wCanvas);
    var ctx = view.ctx, W = view.width, H = view.height, c = view.colors;
    var cx = W / 2, cy = H / 2, unit = Math.min(W, H) * 0.36;
    UI.line(ctx, 14, cy, W - 14, cy, c.border, 1);
    UI.line(ctx, cx, 14, cx, H - 14, c.border, 1);
    ctx.save();
    ctx.strokeStyle = c.gold;
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.arc(cx, cy, unit, 0, Math.PI * 2);
    ctx.stroke();
    ctx.restore();
    UI.label(ctx, "|w| = 1", cx + unit * 0.72, cy - unit * 0.72 - 10, c, "left");
    UI.label(ctx, "Re w", W - 16, cy - 12, c, "right");
    UI.label(ctx, "Im w", cx + 8, 22, c, "left");
    quartet.forEach(function (member, index) {
      if (member.w.pole) return;
      var x = cx + member.w.re * unit;
      var y = cy - member.w.im * unit;
      var clipped = x < 16 || x > W - 16 || y < 16 || y > H - 16;
      if (clipped) {
        var dx = x - cx, dy = y - cy;
        var scale = Math.min((W / 2 - 18) / Math.abs(dx || 1e-9),
                             (H / 2 - 18) / Math.abs(dy || 1e-9));
        x = cx + dx * scale;
        y = cy + dy * scale;
      }
      if (index === 0) {
        UI.point(ctx, x, y, 6, c.text, c.gold);
        UI.label(ctx, clipped ? "w(s), outside panel" : "w(s)", x + (x > W - 150 ? -10 : 10), y - 10, c, x > W - 150 ? "right" : "left");
      } else {
        UI.point(ctx, x, y, 4.5, null, c.text);
        UI.label(ctx, "w(" + member.label + ")", x + 8, y - 9, c, "left");
      }
    });
    if (quartet[0].w.pole) {
      UI.label(ctx, "w(s) is undefined at the pole s = 1.", cx, cy - unit - 18, c, "center");
    }
  }

  function classificationSentence(cls, w) {
    if (w.pole) {
      return "The point s = 1 is the pole of w = s/(1−s), so w is undefined there " +
        "and no interior, critical, or exterior classification applies.";
    }
    if (cls === "critical") {
      return "The point s lies on the critical line Re s = 1/2, and its image w lies " +
        "exactly on the unit circle, with |w| = 1.";
    }
    if (cls === "interior") {
      return "The point s lies to the left of the critical line, and its image w lies " +
        "strictly inside the unit circle, with |w| < 1.";
    }
    return "The point s lies to the right of the critical line, and its image w lies " +
      "strictly outside the unit circle, with |w| > 1.";
  }

  function render() {
    var quartet = GppSim.shadowQuartet(state.sigma, state.t);
    var w = quartet[0].w;
    var cls = quartet[0].classification;
    drawSPlane(quartet);
    drawWPlane(quartet);

    document.getElementById("read-s").textContent = UI.fmtComplex(state.sigma, state.t);
    document.getElementById("read-shadow").textContent =
      UI.fmtComplex(1 - state.sigma, -state.t);
    document.getElementById("read-w").textContent =
      w.pole ? "undefined (pole at s = 1)" : UI.fmtComplex(w.re, w.im);
    document.getElementById("read-abs-w").textContent = w.pole ? "—" : UI.fmt(w.abs);
    document.getElementById("read-arg-w").textContent =
      w.pole ? "—" : UI.fmt(w.arg) + " rad";
    document.getElementById("read-class").textContent =
      w.pole ? "pole" : cls;
    verdict.textContent = classificationSentence(cls, w);

    quartetBody.innerHTML = "";
    quartet.forEach(function (member) {
      var row = document.createElement("tr");
      [member.label,
       UI.fmtComplex(member.sigma, member.t),
       member.w.pole ? "undefined (pole)" : UI.fmtComplex(member.w.re, member.w.im),
       member.w.pole ? "—" : UI.fmt(member.w.abs),
       member.w.pole ? "pole" : member.classification
      ].forEach(function (text, index) {
        var cell = document.createElement("td");
        if (index > 0) cell.className = "num";
        cell.textContent = text;
        row.appendChild(cell);
      });
      quartetBody.appendChild(row);
    });

    sCanvas.setAttribute("aria-label",
      "The s-plane. The point s is " + UI.fmtComplex(state.sigma, state.t) +
      ". " + classificationSentence(cls, w) +
      " Drag the point, or focus this panel and use the arrow keys.");
    wCanvas.setAttribute("aria-label",
      "The w-plane with the unit circle. The image w(s) is " +
      (w.pole ? "undefined at the pole." : UI.fmtComplex(w.re, w.im) +
        ", with modulus " + UI.fmt(w.abs) + "."));
  }

  /* Pointer drag on the s-plane. The sliders and number inputs remain the
   * primary controls, so nothing here is pointer-only. */
  var dragging = false;
  function dragTo(event) {
    var rect = sCanvas.getBoundingClientRect();
    var s = xyToS(rect.width, rect.height, event.clientX - rect.left, event.clientY - rect.top);
    sigmaControl.set(Math.round(s.sigma * 100) / 100);
    tControl.set(Math.round(s.t * 20) / 20);
  }
  sCanvas.addEventListener("pointerdown", function (event) {
    dragging = true;
    sCanvas.setPointerCapture(event.pointerId);
    dragTo(event);
  });
  sCanvas.addEventListener("pointermove", function (event) {
    if (dragging) dragTo(event);
  });
  sCanvas.addEventListener("pointerup", function () { dragging = false; });
  sCanvas.addEventListener("pointercancel", function () { dragging = false; });

  /* Keyboard control on the focused s-plane panel. */
  sCanvas.addEventListener("keydown", function (event) {
    var step = event.shiftKey ? 10 : 1;
    var handled = true;
    if (event.key === "ArrowLeft") sigmaControl.set(state.sigma - 0.01 * step);
    else if (event.key === "ArrowRight") sigmaControl.set(state.sigma + 0.01 * step);
    else if (event.key === "ArrowUp") tControl.set(state.t + 0.05 * step);
    else if (event.key === "ArrowDown") tControl.set(state.t - 0.05 * step);
    else handled = false;
    if (handled) event.preventDefault();
  });

  document.querySelectorAll("[data-preset]").forEach(function (button) {
    button.addEventListener("click", function () {
      sigmaControl.set(parseFloat(button.getAttribute("data-sigma")));
      tControl.set(parseFloat(button.getAttribute("data-t")));
    });
  });

  UI.onRedrawNeeded(render);
  render();
})();
