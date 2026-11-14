// Shared picture kit (tools/generators/kit.py): small wireframe pictures and the reveal moves every panel uses.
var K = (function () {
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
  function txt(parent, x, y, s, cls, size) {
    var t = el("text", { x: x, y: y, class: cls || "lab-fg mid" }, parent);
    if (size) t.setAttribute("style", "font-size:" + size + "px");
    t.textContent = s;
    return t;
  }
  // a rounded card centred on (cx, cy): o.lit white outline, o.dash dashed; the title sits inside
  function card(parent, cx, cy, w, h, title, o) {
    o = o || {};
    var g = el("g", {}, parent);
    g.box = el("rect", { x: cx - w / 2, y: cy - h / 2, width: w, height: h, rx: o.rx == null ? 14 : o.rx,
      class: o.dash ? "k-dash" : o.lit ? "card-fg" : "card" }, g);
    if (title) g.t = txt(g, cx, cy + (o.size || 28) * 0.36, title, o.cls || (o.lit ? "lab-fg mid" : "lab mid"), o.size);
    return g;
  }
  // a card of monospace lines from (x0, y0): rows are {t: text, c: class}; g.rows holds the text nodes
  function sheet(parent, x0, y0, w, rows, o) {
    o = o || {};
    var lh = o.lh || 52, pad = o.pad || 30, h = pad * 2 + rows.length * lh - 18;
    var g = el("g", {}, parent);
    g.box = el("rect", { x: x0, y: y0, width: w, height: h, rx: 14, class: o.dim ? "card" : "card-fg" }, g);
    g.rows = rows.map(function (r, i) {
      var t = el("text", { x: x0 + pad, y: y0 + pad + 22 + i * lh, class: r.c || "k-code" }, g);
      t.textContent = r.t;
      return t;
    });
    g.h = h;
    return g;
  }
  // a server as a wireframe cube centred near (x, y); g.hi brightens it, the label sits under it
  function server(parent, x, y, s, label) {
    var g = el("g", {}, parent), B = G.box(G.iso({ ox: x, oy: y + s * 0.45, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]);
    G.wire(el("g", {}, g), B, { fill: true });
    g.hi = el("g", { class: "hi", opacity: 0 }, g);
    G.wire(g.hi, B, { fill: true });
    if (label) g.lab = txt(g, x, y + s * 0.78 + 46, label, "lab-fg mid");
    return g;
  }
  // a database cylinder: top ellipse centred on (cx, y), body height h; lit draws it white
  function db(parent, cx, y, rx, h, label, lit) {
    var ry = Math.round(rx * 0.32), g = el("g", {}, parent), c = lit ? " k-cyl-on" : "";
    el("path", { d: "M" + (cx - rx) + " " + y + "V" + (y + h) + "A" + rx + " " + ry + " 0 0 0 " + (cx + rx) + " " + (y + h) + "V" + y + "Z", class: "cyl" + c }, g);
    [h / 3, 2 * h / 3].forEach(function (d) {
      el("path", { d: "M" + (cx - rx) + " " + (y + d) + "A" + rx + " " + ry + " 0 0 0 " + (cx + rx) + " " + (y + d), class: "cyl-band" }, g);
    });
    el("ellipse", { cx: cx, cy: y, rx: rx, ry: ry, class: "cyl-top" + c }, g);
    if (label) g.lab = txt(g, cx, y + h + ry + 46, label, "lab-fg mid");
    return g;
  }
  // a browser window: card, top bar and three dots
  function browser(parent, cx, cy, w, h, label) {
    var g = el("g", {}, parent), x0 = cx - w / 2, y0 = cy - h / 2;
    el("rect", { x: x0, y: y0, width: w, height: h, rx: 12, class: "card-fg" }, g);
    el("path", { d: "M" + x0 + " " + (y0 + 34) + "H" + (x0 + w), class: "ln" }, g);
    [0, 1, 2].forEach(function (k) { el("circle", { cx: x0 + 22 + k * 20, cy: y0 + 17, r: 5, class: "dotf" }, g); });
    if (label) g.lab = txt(g, cx, y0 + h + 46, label, "lab-fg mid");
    return g;
  }
  function phone(parent, x, y, label, s) {
    s = s || 1;
    var g = el("g", {}, parent), w = 96 * s, h = 160 * s;
    el("rect", { x: x - w / 2, y: y - h / 2, width: w, height: h, rx: 16 * s, class: "card-fg" }, g);
    el("path", { d: "M" + (x - 16 * s) + " " + (y + h / 2 - 18 * s) + "H" + (x + 16 * s), class: "ln" }, g);
    if (label) g.lab = txt(g, x, y + h / 2 + 46, label, "lab-fg mid");
    return g;
  }
  function laptop(parent, x, y, label, s) {
    s = s || 1;
    var g = el("g", {}, parent);
    el("rect", { x: x - 75 * s, y: y - 52 * s, width: 150 * s, height: 96 * s, rx: 8, class: "card-fg" }, g);
    el("path", { d: "M" + (x - 98 * s) + " " + (y + 56 * s) + "H" + (x + 98 * s) + "L" + (x + 84 * s) + " " + (y + 44 * s) + "H" + (x - 84 * s) + "Z", class: "card-fg" }, g);
    if (label) g.lab = txt(g, x, y + 56 * s + 48, label, "lab-fg mid");
    return g;
  }
  // a person: head and shoulders standing on (x, y + 58 s)
  function person(parent, x, y, s, dim) {
    s = s || 1;
    var g = el("g", {}, parent), c = dim ? "k-usr-d" : "usr-h";
    el("circle", { cx: x, cy: y - 46 * s, r: 24 * s, class: c }, g);
    el("path", { d: "M" + (x - 46 * s) + " " + (y + 58 * s) + "V" + (y + 34 * s) + "Q" + (x - 46 * s) + " " + (y - 8 * s) + " " + x + " " + (y - 8 * s) +
      "Q" + (x + 46 * s) + " " + (y - 8 * s) + " " + (x + 46 * s) + " " + (y + 34 * s) + "V" + (y + 58 * s), class: dim ? "k-usr-d" : "usr-b" }, g);
    return g;
  }
  // a cloud outline: flat base, three bumps
  function cloud(parent, cx, cy, label, s) {
    s = s || 1;
    var d = "M" + (cx - 95 * s) + " " + (cy + 35 * s) + "H" + (cx + 95 * s) +
      "A" + 40 * s + " " + 40 * s + " 0 0 0 " + (cx + 62 * s) + " " + (cy - 18 * s) +
      "A" + 54 * s + " " + 54 * s + " 0 0 0 " + (cx - 30 * s) + " " + (cy - 36 * s) +
      "A" + 46 * s + " " + 46 * s + " 0 0 0 " + (cx - 95 * s) + " " + (cy + 35 * s) + "Z";
    var g = el("g", {}, parent);
    el("path", { d: d, class: "k-cloud" }, g);
    if (label) g.lab = txt(g, cx, cy + 35 * s + 46, label, "lab-fg mid");
    return g;
  }
  // a page with a folded corner and text lines, centred on (cx, cy)
  function page(parent, cx, cy, o) {
    o = o || {};
    var w = o.w || 110, h = o.h || 140, f = 26, x0 = cx - w / 2, y0 = cy - h / 2, x1 = cx + w / 2, y1 = cy + h / 2;
    var g = el("g", {}, parent), c = o.lit ? "k-pg-on" : "k-pg";
    el("path", { d: "M" + x0 + " " + y0 + "H" + (x1 - f) + "L" + x1 + " " + (y0 + f) + "V" + y1 + "H" + x0 + "Z", class: c }, g);
    el("path", { d: "M" + (x1 - f) + " " + y0 + "V" + (y0 + f) + "H" + x1, class: c }, g);
    [0.6, 0.85, 0.7, 0.45].forEach(function (k, i) {
      var yy = y0 + 46 + i * 22;
      if (yy < y1 - 14) el("path", { d: "M" + (x0 + 18) + " " + yy + "H" + (x0 + 18 + (w - 36) * k).toFixed(1), class: o.lit ? "k-l-on" : "k-l" }, g);
    });
    return g;
  }
  // an envelope of width w, centred
  function envelope(parent, cx, cy, w, lit) {
    var h = Math.round(w * 0.64), x0 = cx - w / 2, y0 = cy - h / 2, g = el("g", {}, parent);
    el("rect", { x: x0, y: y0, width: w, height: h, rx: 8, class: lit ? "k-env-on" : "k-env" }, g);
    el("path", { d: "M" + (x0 + 6) + " " + (y0 + 8) + "L" + cx + " " + (cy + h * 0.12) + "L" + (x0 + w - 6) + " " + (y0 + 8), class: lit ? "k-flap-on" : "k-flap" }, g);
    return g;
  }
  // a closed padlock, centred on the body
  function lock(parent, cx, cy, s) {
    s = s || 1;
    var g = el("g", {}, parent), w = 64 * s, h = 52 * s, top = cy - h / 2;
    el("path", { d: "M" + (cx - 20 * s) + " " + top + "V" + (top - 16 * s) + "A" + 20 * s + " " + 20 * s + " 0 0 1 " + (cx + 20 * s) + " " + (top - 16 * s) + "V" + top, class: "k-shk" }, g);
    el("rect", { x: cx - w / 2, y: top, width: w, height: h, rx: 8 * s, class: "k-lock" }, g);
    el("circle", { cx: cx, cy: cy - 2 * s, r: 6 * s, class: "k-hole" }, g);
    return g;
  }
  // a key: ring on the left, blade with two teeth to the right
  function key(parent, cx, cy, s, dim) {
    s = s || 1;
    var g = el("g", {}, parent), c = dim ? "k-key-d" : "k-key";
    el("circle", { cx: cx - 30 * s, cy: cy, r: 16 * s, class: c }, g);
    el("path", { d: "M" + (cx - 14 * s) + " " + cy + "H" + (cx + 40 * s) + "M" + (cx + 26 * s) + " " + cy + "V" + (cy + 13 * s) +
      "M" + (cx + 38 * s) + " " + cy + "V" + (cy + 10 * s), class: c }, g);
    return g;
  }
  function check(parent, x, y, r) {
    r = r || 20;
    var k = r / 20, g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("circle", { r: r, class: "chk-c" }, i);
    el("path", { d: "M" + (-8 * k) + " " + (0.5 * k) + "L" + (-2.5 * k) + " " + (6.5 * k) + "L" + (8.5 * k) + " " + (-6 * k), class: "chk-m" }, i);
    return i;
  }
  function cross(parent, x, y, r) {
    r = r || 18;
    var a = Math.round(r * 0.4), g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("circle", { r: r, class: "x-c" }, i);
    el("path", { d: "M" + (-a) + " " + (-a) + "L" + a + " " + a + "M" + a + " " + (-a) + "L" + (-a) + " " + a, class: "x-m" }, i);
    return i;
  }
  function qmark(parent, x, y, r) {
    r = r || 26;
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("circle", { r: r, class: "q-c" }, i);
    el("text", { x: 0, y: 11, class: "q-t" }, i).textContent = "?";
    return i;
  }
  // a horizontal meter: grey track, white fill to frac; g.fill is the white part
  function meter(parent, x0, y, w, frac) {
    var g = el("g", {}, parent);
    el("path", { d: "M" + x0 + " " + y + "H" + (x0 + w), class: "bar-t" }, g);
    g.fill = el("path", { d: "M" + x0 + " " + y + "H" + (x0 + w * frac).toFixed(1), class: "bar-f" }, g);
    return g;
  }
  // a small solid cube on the move; place it with travel()
  function packet(parent, s) {
    s = s || 20;
    var g = el("g", { opacity: 0 }, parent);
    G.solid(g, G.box(G.iso({ ox: 0, oy: s / 2, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]));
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
    d = d || 0.4;
    G.draw(tl, a.line, t, d);
    tl.fromTo(a.head, { opacity: 0 }, { opacity: 1, duration: 0.12 }, t + d - 0.08);
  }
  // hidden until t, then fades in
  function reveal(tl, node, t, d) {
    tl.fromTo(node, { opacity: 0 }, { opacity: 1, duration: d || 0.3, ease: "power2.out" }, at(t));
  }
  // a state change on something already drawn
  function fade(tl, node, t, a, b, d) {
    tl.fromTo(node, { opacity: a }, { opacity: b, duration: d || 0.3, ease: "power2.out", immediateRender: false }, at(t));
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, at(t));
  }
  function popIn(tl, node, t) {
    tl.fromTo(node, { opacity: 0, scale: 0.4, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, at(t));
  }
  function punch(tl, node, t, s) {
    s = s || 1.08;
    t = at(t);
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  function light(tl, g, t) { fade(tl, g.hi, t, 0, 1, 0.3); }
  // a line drawn through something, from x0 to x1 at y
  function strike(tl, parent, x0, x1, y, t) {
    var l = el("path", { d: "M" + x0 + " " + y + "H" + x1, class: "k-strike" }, parent);
    G.draw(tl, l, at(t), 0.3);
    return l;
  }
  return { el: el, at: at, seg: seg, arrow: arrow, txt: txt, card: card, sheet: sheet, server: server, db: db,
    browser: browser, phone: phone, laptop: laptop, person: person, cloud: cloud, page: page, envelope: envelope,
    lock: lock, key: key, check: check, cross: cross, qmark: qmark, meter: meter, packet: packet, travel: travel,
    drawArrow: drawArrow, reveal: reveal, fade: fade, pop: pop, popIn: popIn, punch: punch, light: light, strike: strike };
})();
// Episode 42's picture: one log-scale ruler from 1 ns to 1 s that every step marks, under a small picture of the
// thing being timed (a memory stick, an SSD, two servers, a disk, two places across an ocean).
var LT = (function () {
  var el = G.el, X0 = 150, X1 = 930;
  function xAt(ns) { return X0 + (X1 - X0) * Math.log(ns) / Math.log(1e9); }
  // the ruler: a track, decade ticks, labels at 1 ns, 1 us, 1 ms, 1 s; g.mark(ns) adds a lit marker
  function ruler(parent, y) {
    var g = el("g", {}, parent);
    el("path", { d: "M" + X0 + " " + y + "H" + X1, class: "bar-t" }, g);
    for (var d = 0; d <= 9; d++) {
      var x = X0 + (X1 - X0) * d / 9;
      el("path", { d: "M" + x + " " + (y - (d % 3 ? 8 : 16)) + "V" + (y + (d % 3 ? 8 : 16)), class: d % 3 ? "ln" : "ln-fg" }, g);
    }
    [["1 ns", 0], ["1 µs", 3], ["1 ms", 6], ["1 s", 9]].forEach(function (r) {
      K.txt(g, X0 + (X1 - X0) * r[1] / 9, y + 56, r[0], "lab mid sm");
    });
    g.mark = function (ns, cls) {
      var m = el("g", {}, g), x = xAt(ns);
      el("path", { d: "M" + x + " " + (y - 30) + "V" + (y + 12), class: cls || "lt-mark" }, m);
      el("circle", { cx: x, cy: y - 34, r: 9, class: "fg" }, m);
      return m;
    };
    g.fill = function (ns) { return el("path", { d: "M" + X0 + " " + y + "H" + xAt(ns).toFixed(1), class: "bar-f" }, g); };
    return g;
  }
  // a memory stick: a long board with chips and gold-finger teeth
  function ram(parent, cx, cy) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - 230, y: cy - 50, width: 460, height: 100, rx: 8, class: "card-fg" }, g);
    for (var i = 0; i < 6; i++) el("rect", { x: cx - 200 + i * 70, y: cy - 30, width: 50, height: 40, rx: 4, class: "lt-chip" }, g);
    for (var j = 0; j < 22; j++) el("path", { d: "M" + (cx - 210 + j * 20) + " " + (cy + 38) + "V" + (cy + 48), class: "ln" }, g);
    return g;
  }
  // an SSD: a flat card with a controller chip and a label stripe
  function ssd(parent, cx, cy) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - 170, y: cy - 70, width: 340, height: 140, rx: 14, class: "card-fg" }, g);
    el("rect", { x: cx - 140, y: cy - 40, width: 90, height: 80, rx: 6, class: "lt-chip" }, g);
    el("path", { d: "M" + (cx - 20) + " " + (cy - 20) + "H" + (cx + 130) + "M" + (cx - 20) + " " + (cy + 10) + "H" + (cx + 100), class: "ln" }, g);
    return g;
  }
  // a spinning disk: platter, spindle, arm
  function disk(parent, cx, cy) {
    var g = el("g", {}, parent);
    el("circle", { cx: cx, cy: cy, r: 95, class: "card-fg" }, g);
    el("circle", { cx: cx, cy: cy, r: 55, class: "ln" }, g);
    el("circle", { cx: cx, cy: cy, r: 10, class: "fg" }, g);
    g.arm = el("path", { d: "M" + (cx + 150) + " " + (cy + 80) + "L" + (cx + 40) + " " + (cy - 40), class: "lt-arm" }, g);
    el("circle", { cx: cx + 150, cy: cy + 80, r: 12, class: "fg" }, g);
    return g;
  }
  return { ruler: ruler, ram: ram, ssd: ssd, disk: disk, xAt: xAt };
})();
