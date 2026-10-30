// Episode 25's picture (simplified, from Google Search Central's guide to how Search works): a search box,
// pages drawn as outlines with a folded corner, GOOGLEBOT as a wireframe cube, a browser window, and the index
// as a database cylinder. White means "the thing being talked about". No logos or brand colours.
var GS = (function () {
  var el = G.el;

  function at(t) { return Math.max(0.05, t); }
  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln" }, parent);
  }
  function arrow(parent, a, b, cls) {
    var g = el("g", {}, parent);
    g.line = seg(g, a, b, cls || "ln-fg");
    g.head = G.arrowHead(g, b[0], b[1], Math.atan2(b[1] - a[1], b[0] - a[0]), cls || "ln-fg");
    return g;
  }
  // a search box: a rounded field, a magnifier and the query
  function search(parent, cx, cy, w, h, q, size) {
    var g = el("g", {}, parent), x0 = cx - w / 2, mx = x0 + h / 2 + 6, my = cy - 4;
    el("rect", { x: x0, y: cy - h / 2, width: w, height: h, rx: h / 2, class: "card-fg" }, g);
    el("circle", { cx: mx, cy: my, r: 13, class: "ln-fg" }, g);
    el("path", { d: "M" + (mx + 9) + " " + (my + 9) + "L" + (mx + 19) + " " + (my + 19), class: "ln-fg" }, g);
    var t = el("text", { x: mx + 42, y: cy + size * 0.36, class: "mono-fg" }, g);
    t.setAttribute("style", "font-size:" + size + "px");
    t.textContent = q;
    return g;
  }
  // a web page: an outline with a folded corner and four text lines; o.lit draws it white
  function page(parent, cx, cy, o) {
    o = o || {};
    var w = o.w || 130, h = o.h || 164, f = 30, x0 = cx - w / 2, y0 = cy - h / 2, x1 = cx + w / 2, y1 = cy + h / 2;
    var g = el("g", {}, parent), c = o.lit ? "gs-pg-on" : "gs-pg";
    el("path", { d: "M" + x0 + " " + y0 + "H" + (x1 - f) + "L" + x1 + " " + (y0 + f) + "V" + y1 + "H" + x0 + "Z", class: c }, g);
    el("path", { d: "M" + (x1 - f) + " " + y0 + "V" + (y0 + f) + "H" + x1, class: c + "-f" }, g);
    g.lines = [0.55, 0.85, 0.7, 0.45].map(function (k, i) {
      var y = y0 + 52 + i * 28;
      return el("path", { d: "M" + (x0 + 22) + " " + y + "H" + (x0 + 22 + (w - 44) * k).toFixed(1), class: o.lit ? "gs-l-on" : "gs-l" }, g);
    });
    if (o.label) {
      var t = el("text", { x: cx, y: y1 + 48, class: (o.lit ? "lab-fg" : "lab") + " mid" }, g);
      t.textContent = o.label;
    }
    return g;
  }
  // a sitemap: a list card of the site's page addresses
  function sitemap(parent, cx, cy) {
    var g = el("g", {}, parent), w = 230, h = 150, x0 = cx - w / 2, y0 = cy - h / 2;
    el("rect", { x: x0, y: y0, width: w, height: h, rx: 12, class: "card-fg" }, g);
    var t = el("text", { x: cx, y: y0 + 42, class: "lab-fg mid" }, g);
    t.textContent = "SITEMAP";
    [0.75, 0.55, 0.85].forEach(function (k, i) {
      var y = y0 + 74 + i * 26;
      el("circle", { cx: x0 + 28, cy: y, r: 4, class: "dotf" }, g);
      el("path", { d: "M" + (x0 + 44) + " " + y + "H" + (x0 + 44 + (w - 70) * k).toFixed(1), class: "gs-l" }, g);
    });
    return g;
  }
  // a database cylinder: top ellipse at y, body height h; o.lit draws it white
  function cyl(parent, cx, y, rx, ry, h, o) {
    o = o || {};
    var g = el("g", {}, parent), c = o.lit ? " gs-cyl-on" : "";
    el("path", { d: "M" + (cx - rx) + " " + y + "V" + (y + h) + "A" + rx + " " + ry + " 0 0 0 " + (cx + rx) + " " + (y + h) + "V" + y + "Z", class: "cyl" + c }, g);
    [h / 3, 2 * h / 3].forEach(function (d) {
      el("path", { d: "M" + (cx - rx) + " " + (y + d) + "A" + rx + " " + ry + " 0 0 0 " + (cx + rx) + " " + (y + d), class: "cyl-band" }, g);
    });
    el("ellipse", { cx: cx, cy: y, rx: rx, ry: ry, class: "cyl-top" + c }, g);
    if (o.label) {
      var t = el("text", { x: cx, y: y + h + ry + 48, class: "lab-fg mid" }, g);
      t.textContent = o.label;
    }
    return g;
  }
  // the web, dim: a wireframe globe
  function globe(parent, cx, cy, r) {
    var g = el("g", {}, parent);
    el("circle", { cx: cx, cy: cy, r: r, class: "gs-glb" }, g);
    el("ellipse", { cx: cx, cy: cy, rx: r * 0.42, ry: r, class: "gs-glb-l" }, g);
    [-0.5, 0, 0.5].forEach(function (k) {
      var y = cy + k * r, hw = Math.sqrt(1 - k * k) * r;
      el("path", { d: "M" + (cx - hw).toFixed(1) + " " + y + "H" + (cx + hw).toFixed(1), class: "gs-glb-l" }, g);
    });
    return g;
  }
  // a wireframe cube (Googlebot); g.hi brightens it
  function cube(parent, x, y, s, label) {
    var g = el("g", {}, parent), B = G.box(G.iso({ ox: x, oy: y + s * 0.45, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]);
    G.wire(el("g", {}, g), B, { fill: true });
    var hi = el("g", { class: "hi", opacity: 0 }, g);
    G.wire(hi, B, { fill: true });
    if (label) {
      var t = el("text", { x: x, y: y + s * 0.78 + 52, class: "lab-fg mid" }, g);
      t.textContent = label;
    }
    g.hi = hi;
    return g;
  }
  // a browser window showing a rendered page: a picture block and text lines
  function browser(parent, cx, cy, w, h) {
    var g = el("g", {}, parent), x0 = cx - w / 2, y0 = cy - h / 2;
    el("rect", { x: x0, y: y0, width: w, height: h, rx: 12, class: "card-fg" }, g);
    el("path", { d: "M" + x0 + " " + (y0 + 34) + "H" + (x0 + w), class: "ln" }, g);
    [0, 1, 2].forEach(function (k) { el("circle", { cx: x0 + 22 + k * 20, cy: y0 + 17, r: 5, class: "dotf" }, g); });
    el("rect", { x: x0 + 20, y: y0 + 52, width: 70, height: 56, rx: 6, class: "gs-blk" }, g);
    [0, 1, 2].forEach(function (k) {
      el("path", { d: "M" + (x0 + 106) + " " + (y0 + 60 + k * 20) + "H" + (x0 + w - 22 - k * 26), class: "gs-l-on" }, g);
    });
    [0, 1].forEach(function (k) {
      el("path", { d: "M" + (x0 + 20) + " " + (y0 + 128 + k * 20) + "H" + (x0 + w - 22 - k * 70), class: "gs-l" }, g);
    });
    return g;
  }
  // one search result: rank number, title line, address line
  function result(parent, k, y, lit) {
    var g = el("g", {}, parent), w = [460, 400, 430][k], u = [260, 220, 240][k];
    el("circle", { cx: 290, cy: y, r: 22, class: lit ? "gs-rk-on" : "gs-rk" }, g);
    var t = el("text", { x: 290, y: y + 9, class: lit ? "gs-rk-t gs-rk-t-on" : "gs-rk-t" }, g);
    t.textContent = String(k + 1);
    el("path", { d: "M340 " + (y - 10) + "H" + (340 + w), class: lit ? "gs-res-on" : "gs-res" }, g);
    el("path", { d: "M340 " + (y + 16) + "H" + (340 + u), class: "gs-url" }, g);
    return g;
  }
  function cross(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("circle", { r: 18, class: "x-c" }, i);
    el("path", { d: "M-7 -7L7 7M7 -7L-7 7", class: "x-m" }, i);
    return i;
  }
  function check(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("circle", { r: 20, class: "chk-c" }, i);
    el("path", { d: "M-8 0.5L-2.5 6.5L8.5 -6", class: "chk-m" }, i);
    return i;
  }
  // a small page on the move
  function doc(parent) {
    var g = el("g", { opacity: 0 }, parent);
    el("path", { d: "M-17 -22H7L17 -12V22H-17Z", class: "doc" }, g);
    el("path", { d: "M-9 -4H9M-9 4H9M-9 12H5", class: "doc-l" }, g);
    return g;
  }
  function travel(tl, node, a, b, t, d) {
    t = at(t);
    tl.fromTo(node, { x: a[0], y: a[1], opacity: 0 }, { opacity: 1, duration: 0.08, immediateRender: false }, t);
    tl.fromTo(node, { x: a[0], y: a[1] }, { x: b[0], y: b[1], duration: d, ease: "power1.inOut", immediateRender: false }, t);
    tl.fromTo(node, { opacity: 1 }, { opacity: 0, duration: 0.1, immediateRender: false }, t + d - 0.06);
    return t + d;
  }
  function drawArrow(tl, a, t, d) {
    t = at(t);
    G.draw(tl, a.line, t, d);
    tl.fromTo(a.head, { opacity: 0 }, { opacity: 1, duration: 0.12 }, t + d - 0.08);
  }
  function show(tl, node, t, d) {
    tl.fromTo(node, { opacity: 0 }, { opacity: 1, duration: d || 0.3, immediateRender: false }, at(t));
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, at(t));
  }
  function popIn(tl, node, t) {
    tl.fromTo(node, { opacity: 0, scale: 0.4, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, at(t));
  }
  function punch(tl, node, t, s) {
    s = s || 1.1;
    t = at(t);
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  return { at: at, seg: seg, arrow: arrow, search: search, page: page, sitemap: sitemap, cyl: cyl, globe: globe,
    cube: cube, browser: browser, result: result, cross: cross, check: check, doc: doc, travel: travel,
    drawArrow: drawArrow, show: show, pop: pop, popIn: popIn, punch: punch };
})();
