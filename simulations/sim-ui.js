/* GPPWiki simulations: browser-only drawing and control helpers.
 * The mathematics lives in sim-core.js; this file only renders it.
 * Nothing here animates: every redraw is a direct response to a control,
 * a pointer, a key, a resize, or a theme change, so the pages are still
 * under prefers-reduced-motion by construction. */
(function () {
  "use strict";

  function themeColors() {
    var style = getComputedStyle(document.documentElement);
    function v(name, fallback) {
      var value = style.getPropertyValue(name).trim();
      return value || fallback;
    }
    return {
      gold: v("--gold", "#D99A16"),
      text: v("--text", "#e8e6e1"),
      muted: v("--muted", "#a7adb8"),
      faint: v("--faint", "#7c8492"),
      border: v("--border", "#262d38"),
      surface: v("--surface", "#14181f"),
      bg: v("--bg", "#0b0d10"),
      mono: v("--mono", "monospace"),
      sans: v("--sans", "sans-serif")
    };
  }

  /* Size the canvas backing store to its CSS box and the device pixel
   * ratio, then return the 2d context in CSS-pixel coordinates. */
  function prepare(canvas) {
    var rect = canvas.getBoundingClientRect();
    var ratio = window.devicePixelRatio || 1;
    var width = Math.max(240, Math.round(rect.width));
    var height = Math.max(180, Math.round(rect.height));
    if (canvas.width !== width * ratio || canvas.height !== height * ratio) {
      canvas.width = width * ratio;
      canvas.height = height * ratio;
    }
    var ctx = canvas.getContext("2d");
    ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
    ctx.clearRect(0, 0, width, height);
    return { ctx: ctx, width: width, height: height, colors: themeColors() };
  }

  function line(ctx, x1, y1, x2, y2, color, width, dash) {
    ctx.save();
    ctx.strokeStyle = color;
    ctx.lineWidth = width || 1;
    if (dash) ctx.setLineDash(dash);
    ctx.beginPath();
    ctx.moveTo(x1, y1);
    ctx.lineTo(x2, y2);
    ctx.stroke();
    ctx.restore();
  }

  function point(ctx, x, y, radius, fill, stroke) {
    ctx.save();
    ctx.beginPath();
    ctx.arc(x, y, radius, 0, Math.PI * 2);
    if (fill) { ctx.fillStyle = fill; ctx.fill(); }
    if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = 1.5; ctx.stroke(); }
    ctx.restore();
  }

  function label(ctx, text, x, y, colors, align) {
    ctx.save();
    ctx.fillStyle = colors.muted;
    ctx.font = "12px " + colors.sans;
    ctx.textAlign = align || "left";
    ctx.textBaseline = "middle";
    ctx.fillText(text, x, y);
    ctx.restore();
  }

  /* Format with up to six decimal places, trailing zeros removed, and a
   * true minus sign. Negative zero reads as zero. */
  function fmt(value, places) {
    if (value === null || value === undefined || !isFinite(value)) return "—";
    var text = Number(value).toFixed(places === undefined ? 6 : places);
    if (text.indexOf(".") !== -1) text = text.replace(/0+$/, "").replace(/\.$/, "");
    if (text === "-0") text = "0";
    return text.replace("-", "−");
  }

  function fmtComplex(re, im) {
    if (re === null || im === null) return "undefined (pole)";
    var sign = im < 0 ? "−" : "+";
    return fmt(re) + " " + sign + " " + fmt(Math.abs(im)) + "i";
  }

  /* Keep a range slider and a number input in agreement and report every
   * change through one callback. Both controls carry the same labelled
   * range, so keyboard operation needs no pointer at all. */
  function bindControl(rangeEl, numberEl, onChange) {
    function fromRange() {
      numberEl.value = rangeEl.value;
      onChange(parseFloat(rangeEl.value));
    }
    function fromNumber() {
      var value = parseFloat(numberEl.value);
      if (!isFinite(value)) return;
      value = GppSim.clamp(value, parseFloat(rangeEl.min), parseFloat(rangeEl.max));
      rangeEl.value = value;
      onChange(value);
    }
    rangeEl.addEventListener("input", fromRange);
    numberEl.addEventListener("input", fromNumber);
    numberEl.addEventListener("change", function () {
      numberEl.value = rangeEl.value;
    });
    return {
      set: function (value) {
        value = GppSim.clamp(value, parseFloat(rangeEl.min), parseFloat(rangeEl.max));
        rangeEl.value = value;
        numberEl.value = fmt(value, 4).replace("−", "-");
        onChange(value);
      },
      get: function () { return parseFloat(rangeEl.value); }
    };
  }

  /* Redraw when the theme toggles or the layout resizes. The theme button
   * in app.js dispatches gppwiki:theme on the document. */
  function onRedrawNeeded(redraw) {
    document.addEventListener("gppwiki:theme", redraw);
    var timer = null;
    window.addEventListener("resize", function () {
      if (timer) clearTimeout(timer);
      timer = setTimeout(redraw, 120);
    });
  }

  window.GppSimUI = {
    prepare: prepare,
    line: line,
    point: point,
    label: label,
    fmt: fmt,
    fmtComplex: fmtComplex,
    bindControl: bindControl,
    onRedrawNeeded: onRedrawNeeded
  };
})();
