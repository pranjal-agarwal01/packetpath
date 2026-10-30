// Episode 23's picture: your BROWSER on the left, the SERVER on the right and the connection between them.
// A connection is a line (HTTP/1.1) or a pipe (HTTP/2, HTTP/3); a stream is a run of lettered packets (A, B, C).
// Packet motion is a pure function of the panel clock (one proxy tween per panel), so every frame seeks cleanly.
// build.py joins this file into one line: no comments after code, and every statement ends with a semicolon.
var HV = (function () {
  var el = G.el;
  var Y = 1300, BX = 200, SX = 880, X0 = 305, X1 = 795, LAB = 1441;
  var V = 230, XA = X0 + 24, XB = X1 - 24, D = (XB - XA) / V;

  function browser(parent) {
    var g = el("g", {}, parent), w = 190, h = 190;
    el("rect", { x: BX - w / 2, y: Y - h / 2, width: w, height: h, rx: 14, class: "card-fg" }, g);
    el("path", { d: "M" + (BX - w / 2) + " " + (Y - h / 2 + 36) + "H" + (BX + w / 2), class: "ln" }, g);
    [0, 1, 2].forEach(function (k) {
      el("circle", { cx: BX - w / 2 + 24 + k * 20, cy: Y - h / 2 + 18, r: 5, class: "dotf" }, g);
    });
    el("text", { x: BX, y: LAB, class: "lab-fg mid" }, g).textContent = "BROWSER";
    return g;
  }
  function server(parent) {
    var g = el("g", {}, parent), s = 110;
    G.wire(g, G.box(G.iso({ ox: SX, oy: Y + s * 0.45, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]), { fill: true });
    el("text", { x: SX, y: LAB, class: "lab-fg mid" }, g).textContent = "SERVER";
    return g;
  }
  // a phone, centred on (x, y)
  function phone(parent, x, y) {
    var g = el("g", {}, parent);
    el("rect", { x: x - 55, y: y - 95, width: 110, height: 190, rx: 18, class: "card-fg" }, g);
    el("path", { d: "M" + (x - 16) + " " + (y - 74) + "H" + (x + 16), class: "ln" }, g);
    el("path", { d: "M" + (x - 22) + " " + (y + 76) + "H" + (x + 22), class: "ln" }, g);
    el("text", { x: x, y: LAB, class: "lab-fg mid" }, g).textContent = "PHONE";
    return g;
  }
  // where a horizontal line at height y meets the server cube's left side
  function edge(y) { return y >= 1260 ? X1 : X1 + (1260 - y) * 1.43; }
  function line(parent, y, cls) {
    return el("path", { d: "M" + X0 + " " + y + "H" + edge(y), class: cls || "ln" }, parent);
  }
  // one connection drawn as a pipe of height h; lanes inside it are its streams
  function pipe(parent, h) {
    return el("rect", { x: X0, y: Y - h / 2, width: X1 - X0, height: h, rx: Math.min(h / 2, 26), class: "pipe" }, parent);
  }
  function lane(parent, y) {
    return el("path", { d: "M" + XA + " " + y + "H" + XB, class: "lane" }, parent);
  }
  // a name tag on a connection (outline) and the step's one message (filled)
  function tag(parent, y, text, x) {
    return G.pill(parent, x || (X0 + X1) / 2, y, text, { align: "mid", size: 26, h: 42, outline: true });
  }
  function say(parent, text, y, size) {
    return G.pill(parent, 540, y || 1062, text, { align: "mid", size: size || 30, h: size ? 52 : 54 });
  }
  // a stream packet: a white square with its stream's letter, centred on (0, 0); g.off is its waiting look
  // (hollow and dashed, letter still readable), cross-faded in while the packet is held
  function spkt(parent, letter) {
    var g = el("g", { opacity: 0 }, parent), on = el("g", {}, g), off = el("g", { opacity: 0 }, g);
    el("rect", { x: -18, y: -18, width: 36, height: 36, rx: 6, class: "sp" }, on);
    el("text", { x: 0, y: 8, class: "sp-t", "data-layout-allow-overlap": "" }, on).textContent = letter;
    el("rect", { x: -17, y: -17, width: 34, height: 34, rx: 6, class: "sp-w" }, off);
    el("text", { x: 0, y: 8, class: "sp-wt", "data-layout-allow-overlap": "" }, off).textContent = letter;
    g.on = on;
    g.off = off;
    return g;
  }
  // a plain request: the series' small solid cube
  function cube(parent) {
    var g = el("g", { opacity: 0 }, parent);
    G.solid(g, G.box(G.iso({ ox: 0, oy: 10, k: 1 }), [-10, 0, -10], [20, 20, 20]));
    return g;
  }
  function cross(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("circle", { r: 18, class: "x-c" }, i);
    el("path", { d: "M-7 -7L7 7M7 -7L-7 7", class: "x-m" }, i);
    return i;
  }
  // 0 until a, up to 1 over 0.2s, held until b, back to 0 over 0.2s
  function ramp(t, a, b) {
    if (t <= a) return 0;
    if (t <= b) return Math.min(1, (t - a) / 0.2);
    return Math.max(0, Math.min(1, (b - a) / 0.2) - (t - b) / 0.2);
  }
  // the panel clock: paint(t) runs on every seek, from one proxy tween over the whole slot; it only sets
  // transforms and opacities from fixed coordinates (nothing is measured)
  function clock(tl, dur, paint) {
    var S = { t: 0 };
    paint(0);
    tl.fromTo(S, { t: 0 }, { t: dur, duration: dur, ease: "none", immediateRender: false, onUpdate: function () { paint(S.t); } }, 0);
  }
  // packets P = [{ n, e (enters at xs), y, pause: [t0, t1], wait, gone: [t0, t1] }] moving from xs to xe at V px/s;
  // `wait` packets turn hollow while held, `gone` is the lost one
  function place(P, t, xs, xe) {
    var L = Math.abs(xe - xs), dir = xe > xs ? 1 : -1;
    P.forEach(function (p) {
      var run = t - p.e;
      if (p.pause) run -= Math.max(0, Math.min(t, p.pause[1]) - p.pause[0]);
      var d = run * V;
      var a = t < p.e ? 0 : Math.max(0, Math.min(1, d / 16, (L - d) / 16));
      if (p.gone) a *= 1 - ramp(t, p.gone[0], p.gone[1]);
      if (p.n.off) {
        var w = p.pause && p.wait ? ramp(t, p.pause[0] + 0.05, p.pause[1]) : 0;
        p.n.on.setAttribute("opacity", (1 - w).toFixed(3));
        p.n.off.setAttribute("opacity", w.toFixed(3));
      }
      p.n.setAttribute("transform", "translate(" + (xs + dir * d).toFixed(1) + " " + p.y + ")");
      p.n.setAttribute("opacity", a.toFixed(3));
    });
  }
  function flow(tl, dur, P, xs, xe) {
    clock(tl, dur, function (t) { place(P, t, xs == null ? XA : xs, xe == null ? XB : xe); });
  }
  // round trips on the HTTP/1.1 lines: list = [[y, start], ...], d = one way, in seconds
  function trips(tl, parent, dur, list, d) {
    var P = list.map(function (q) { return { n: cube(parent), y: q[0], e: q[1] }; });
    clock(tl, dur, function (t) {
      P.forEach(function (p) {
        var u = (t - p.e) / d, xs = X0 + 16, xe = edge(p.y) - 16, f;
        if (u <= 0 || u >= 2) { p.n.setAttribute("opacity", 0); return; }
        f = u <= 1 ? u : 2 - u;
        f = f * f * (3 - 2 * f);
        p.n.setAttribute("transform", "translate(" + (xs + (xe - xs) * f).toFixed(1) + " " + p.y + ")");
        p.n.setAttribute("opacity", Math.min(1, u * 8, (2 - u) * 8).toFixed(3));
      });
    });
  }
  // the hook's rows: a version pill and three stream bars; the bars not in `flowing` are stalled at the lost packet
  function row(parent, y, label, flowing) {
    var g = el("g", {}, parent), XS = 610, A = 380, B = 930;
    g.lab = G.pill(g, 120, y, label, { size: 30, h: 54 });
    ["A", "B", "C"].forEach(function (s, k) {
      var by = y + (k - 1) * 50, on = flowing.indexOf(s) >= 0;
      el("text", { x: 336, y: by + 9, class: "bar-l" }, g).textContent = s;
      el("path", { d: "M" + A + " " + by + "H" + B, class: "bar-t" }, g);
      el("path", { d: "M" + A + " " + by + "H" + (on ? B : XS), class: on ? "bar-f" : "bar-s" }, g);
    });
    g.x = cross(g, XS + 34, y);
    return g;
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, t);
  }
  function popX(tl, node, t) {
    tl.fromTo(node, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, t);
  }
  function pulse(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  return { Y: Y, X0: X0, X1: X1, XA: XA, XB: XB, V: V, D: D, browser: browser, server: server, phone: phone,
    edge: edge, line: line, pipe: pipe, lane: lane, tag: tag, say: say, spkt: spkt, cube: cube, cross: cross,
    clock: clock, place: place, flow: flow, trips: trips, row: row, pop: pop, popX: popX, pulse: pulse };
})();
