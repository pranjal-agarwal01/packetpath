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
// Episode 46's picture: the four parties in a row (shop terminal, acquirer bank, card network hub, issuer bank),
// a small request card travelling right, the answer travelling back left, and the money moving days later.
var CP = (function () {
  var el = G.el;
  // a bank: pediment, three columns, base; lit draws it white
  function bank(parent, cx, cy, label, lit) {
    var g = el("g", {}, parent), c = lit ? "card-fg" : "card";
    el("path", { d: "M" + (cx - 70) + " " + (cy - 30) + "L" + cx + " " + (cy - 72) + "L" + (cx + 70) + " " + (cy - 30) + "Z", class: c }, g);
    [-45, 0, 45].forEach(function (d) { el("rect", { x: cx + d - 10, y: cy - 22, width: 20, height: 62, class: c }, g); });
    el("rect", { x: cx - 76, y: cy + 42, width: 152, height: 16, rx: 3, class: c }, g);
    if (label) g.lab = K.txt(g, cx, cy + 104, label, lit ? "lab-fg mid sm" : "lab mid sm");
    return g;
  }
  // a payment terminal with a card above it
  function terminal(parent, cx, cy, label) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - 50, y: cy - 60, width: 100, height: 120, rx: 14, class: "card-fg" }, g);
    el("rect", { x: cx - 34, y: cy - 44, width: 68, height: 36, rx: 5, class: "ln" }, g);
    for (var r = 0; r < 2; r++) for (var c = 0; c < 3; c++) el("circle", { cx: cx - 22 + c * 22, cy: cy + 12 + r * 22, r: 5, class: "dotf" }, g);
    if (label) g.lab = K.txt(g, cx, cy + 104, label, "lab-fg mid sm");
    return g;
  }
  // a card: rounded rectangle, chip, stripe
  function card(parent, cx, cy, s) {
    s = s || 1;
    var g = el("g", {}, parent);
    el("rect", { x: cx - 60 * s, y: cy - 38 * s, width: 120 * s, height: 76 * s, rx: 9 * s, class: "cp-card" }, g);
    el("rect", { x: cx - 44 * s, y: cy - 16 * s, width: 24 * s, height: 18 * s, rx: 3, class: "cp-chip" }, g);
    el("path", { d: "M" + (cx - 44 * s) + " " + (cy + 20 * s) + "H" + (cx + 30 * s), class: "ln" }, g);
    return g;
  }
  // the network: a hub with six spokes
  function hub(parent, cx, cy, label, lit) {
    var g = el("g", {}, parent);
    for (var k = 0; k < 6; k++) {
      var a = k * Math.PI / 3;
      el("path", { d: "M" + cx + " " + cy + "L" + (cx + 62 * Math.cos(a)).toFixed(1) + " " + (cy + 62 * Math.sin(a)).toFixed(1), class: "ln" }, g);
      el("circle", { cx: (cx + 62 * Math.cos(a)).toFixed(1), cy: (cy + 62 * Math.sin(a)).toFixed(1), r: 8, class: lit ? "fg" : "dotf" }, g);
    }
    el("circle", { cx: cx, cy: cy, r: 26, class: lit ? "card-fg" : "card" }, g);
    if (label) g.lab = K.txt(g, cx, cy + 104, label, lit ? "lab-fg mid sm" : "lab mid sm");
    return g;
  }
  // the four parties in a row at y; returns them (x = 150, 390, 660, 910)
  var XS = [150, 390, 660, 910];
  function row(parent, y, lit) {
    lit = lit || [];
    return [terminal(parent, XS[0], y, "SHOP"), bank(parent, XS[1], y, "ACQUIRER", lit.indexOf(1) >= 0),
      hub(parent, XS[2], y, "NETWORK", lit.indexOf(2) >= 0), bank(parent, XS[3], y, "YOUR BANK", lit.indexOf(3) >= 0)];
  }
  return { bank: bank, terminal: terminal, card: card, hub: hub, row: row, XS: XS };
})();
