// Episode 24's picture (rate limiter, part 2 of Episode 17): a CLIENT on the left, two SERVERS in the middle
// and, on the right, either one counter card per server (the problem) or one shared store holding the counter (the fix).
var RS = (function () {
  var el = G.el;
  var CLI = [180, 1250], SX = 470, SY = [1150, 1350], S = 64;
  var CX = 800, CW = 240, CH = 72;
  var ST = { t: 1127, b: 1347, rx: 140, ry: 26 }, STY = 1250;

  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln" }, parent);
  }
  // a server: a wireframe cube whose visual centre is (x, yc)
  function cube(parent, x, yc) {
    var g = el("g", {}, parent);
    G.wire(g, G.box(G.iso({ ox: x, oy: yc + 0.44 * S, k: 1 }), [-S / 2, 0, -S / 2], [S, S, S]), { fill: true });
    return g;
  }
  function phone(parent) {
    var g = el("g", {}, parent), x = CLI[0], y = CLI[1];
    el("rect", { x: x - 48, y: y - 78, width: 96, height: 156, rx: 16, class: "card-fg" }, g);
    el("path", { d: "M" + (x - 16) + " " + (y + 60) + "H" + (x + 16), class: "ln" }, g);
    el("text", { x: x, y: y + 120, class: "lab-fg mid" }, g).textContent = "CLIENT";
    return g;
  }
  function cliOut() { return [CLI[0] + 54, CLI[1]]; }
  // where a request leaves the phone (a little clear of its edge, on the wire)
  function cliGo(k) { return [CLI[0] + 68, CLI[1] + (k ? 7 : -7)]; }
  function srvIn(k) { return [SX - 46, SY[k] + 4]; }
  // a counter card: one text per value, stacked, only the first shown (tick() swaps them)
  function card(parent, x, y, texts) {
    var g = el("g", {}, parent);
    el("rect", { x: x - CW / 2, y: y - CH / 2, width: CW, height: CH, rx: 12, class: "card-fg" }, g);
    g.t = texts.map(function (s, i) {
      var t = el("text", { x: x, y: y + 12, class: "cnt", opacity: i ? 0 : 1, "data-layout-allow-overlap": "" }, g);
      t.textContent = s;
      return t;
    });
    return g;
  }
  // the shared store: a cylinder; cls "st" alive, "st-dead" dashed
  function cyl(parent, cls) {
    var g = el("g", {}, parent), x = CX, t = ST.t, b = ST.b, rx = ST.rx, ry = ST.ry;
    el("path", { d: "M" + (x - rx) + " " + t + "V" + b + "A" + rx + " " + ry + " 0 0 0 " + (x + rx) + " " + b + "V" + t, class: cls }, g);
    el("ellipse", { cx: x, cy: t, rx: rx, ry: ry, class: cls }, g);
    return g;
  }
  function store(parent, label, dead) {
    var g = el("g", {}, parent);
    g.ok = cyl(g, "st");
    if (dead) { g.dead = cyl(g, "st-dead"); g.dead.setAttribute("opacity", 0); }
    g.label = el("text", { x: CX, y: ST.b + ST.ry + 47, class: "lab-fg mid" }, g);
    g.label.textContent = label;
    return g;
  }
  // a key and its count, inside the store (values stacked like card())
  function kv(parent, key, vals) {
    var g = el("g", {}, parent), y = STY - 7, w = 236, h = 112;
    el("rect", { x: CX - w / 2, y: y - h / 2, width: w, height: h, rx: 12, class: "card-fg" }, g);
    g.key = el("text", { x: CX, y: y - 18, class: "kv-k" }, g);
    g.key.textContent = key;
    el("path", { d: "M" + (CX - 96) + " " + (y - 2) + "H" + (CX + 96), class: "ln-dim" }, g);
    g.t = vals.map(function (s, i) {
      var t = el("text", { x: CX, y: y + 42, class: "kv-v", opacity: i ? 0 : 1, "data-layout-allow-overlap": "" }, g);
      t.textContent = s;
      return t;
    });
    return g;
  }
  function note(parent, x, y, anchor) {
    var t = el("text", { x: x, y: y, class: "exn " + (anchor || "") }, parent);
    t.textContent = "(EXAMPLE)";
    return t;
  }
  // client, wires and the two servers; mode "cards" adds a counter card per server, "store" wires both servers
  // to the shared store's place on the right
  function net(top, lines, mode, texts) {
    var n = { cw: el("g", {}, lines), sw: el("g", {}, lines) };
    [0, 1].forEach(function (k) { seg(n.cw, cliOut(), srvIn(k)); });
    n.cli = phone(top);
    n.srv = [0, 1].map(function (k) { return cube(top, SX, SY[k]); });
    if (mode === "cards") n.cards = [0, 1].map(function (k) {
      seg(n.sw, [SX + 50, SY[k]], [CX - CW / 2, SY[k]]);
      return card(top, CX, SY[k], texts);
    });
    if (mode === "store") [0, 1].forEach(function (k) { seg(n.sw, [SX + 50, SY[k]], [CX - CW / 2, STY]); });
    return n;
  }
  function packet(parent) {
    var g = el("g", { opacity: 0 }, parent);
    G.solid(g, G.box(G.iso({ ox: 0, oy: 10, k: 1 }), [-10, 0, -10], [20, 20, 20]));
    return g;
  }
  function travel(tl, parent, start, legs, t) {
    var p = packet(parent), at = t, from = start;
    tl.fromTo(p, { x: from[0], y: from[1], opacity: 0 }, { opacity: 1, duration: 0.06, immediateRender: false }, at);
    legs.forEach(function (leg) {
      tl.fromTo(p, { x: from[0], y: from[1] }, { x: leg[0][0], y: leg[0][1], duration: leg[1], ease: "power1.inOut", immediateRender: false }, at);
      at += leg[1]; from = leg[0];
    });
    tl.fromTo(p, { opacity: 1 }, { opacity: 0, duration: 0.08, immediateRender: false }, at - 0.04);
    return at;
  }
  // a "+1" riding the wire from server k into the store; returns its arrival time
  function plus(tl, parent, k, t, d) {
    var A = [SX + 50, SY[k]], B = [CX - CW / 2, STY];
    function p(s) { return [A[0] + s * (B[0] - A[0]), A[1] + s * (B[1] - A[1])]; }
    var a = p(0.2), b = p(0.76);
    var g = el("g", { opacity: 0 }, parent);
    G.pill(g, 0, 0, "+1", { align: "mid", size: 24, h: 36 });
    tl.fromTo(g, { x: a[0], y: a[1], opacity: 0 }, { opacity: 1, duration: 0.08, immediateRender: false }, t);
    tl.fromTo(g, { x: a[0], y: a[1] }, { x: b[0], y: b[1], duration: d, ease: "power1.inOut", immediateRender: false }, t);
    tl.fromTo(g, { opacity: 1 }, { opacity: 0, duration: 0.12, immediateRender: false }, t + d - 0.08);
    return t + d;
  }
  function cross(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", { opacity: 0 }, g);
    el("circle", { r: 18, class: "x-c" }, i);
    el("path", { d: "M-7 -7L7 7M7 -7L-7 7", class: "x-m" }, i);
    return i;
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, t);
  }
  function pulse(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  // a counter's value i -> i + 1 at t (with a small pulse unless quiet)
  function tick(tl, c, i, t, quiet) {
    tl.fromTo(c.t[i], { opacity: 1 }, { opacity: 0, duration: 0.12, immediateRender: false }, t);
    tl.fromTo(c.t[i + 1], { opacity: 0 }, { opacity: 1, duration: 0.12, immediateRender: false }, t);
    if (!quiet) pulse(tl, c, t, 1.06);
  }
  function die(tl, s, t) {
    tl.fromTo(s.ok, { opacity: 1 }, { opacity: 0, duration: 0.35, immediateRender: false }, t);
    tl.fromTo(s.dead, { opacity: 0 }, { opacity: 1, duration: 0.35, immediateRender: false }, t);
    tl.fromTo(s.label, { opacity: 1 }, { opacity: 0.45, duration: 0.35, immediateRender: false }, t);
  }
  return { seg: seg, cube: cube, phone: phone, cliOut: cliOut, cliGo: cliGo, srvIn: srvIn, card: card, store: store, kv: kv, note: note,
    net: net, travel: travel, plus: plus, cross: cross, pop: pop, pulse: pulse, tick: tick, die: die,
    CLI: CLI, SX: SX, SY: SY, CX: CX, CW: CW, ST: ST, STY: STY };
})();
