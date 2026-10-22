// Episode 09's pictures: a row of cache servers with keys wired to them (hash mod N), then the same servers
// and keys on one ring, where each key belongs to the first server clockwise.
var CH = (function () {
  var el = G.el;
  var ROWX = [210, 375, 540, 705, 870], ROWY = 1330;
  var RC = [540, 1225], RR = 192;

  // a server in the row: a small wireframe box with its index underneath
  function server(parent, k, cls) {
    var g = el("g", cls ? { class: cls } : {}, parent);
    G.wire(g, G.box(G.iso({ ox: ROWX[k], oy: ROWY, k: 1 }), [-30, 0, -30], [60, 60, 60]), { fill: true });
    el("text", { x: ROWX[k], y: ROWY + 70, class: cls === "dead" ? "lab mid" : "lab-fg mid" }, g).textContent = "S" + k;
    return g;
  }
  // a key dot above the row at x, wired to server k
  function wireTo(parent, x, y, k, cls) {
    return el("path", { d: "M" + x + " " + (y + 12) + "L" + ROWX[k] + " " + (ROWY - 46), class: cls || "ln-dim" }, parent);
  }
  function dot(parent, x, y, cls) {
    return el("circle", { cx: x, cy: y, r: 10, class: cls || "kdot" }, parent);
  }
  // ring geometry: angle in degrees, clockwise from the top
  function pt(a, r) {
    var t = a * Math.PI / 180, rr = r == null ? RR : r;
    return [RC[0] + rr * Math.sin(t), RC[1] - rr * Math.cos(t)];
  }
  function arc(a0, a1, r) {
    var p = pt(a0, r), q = pt(a1, r), large = (a1 - a0) % 360 > 180 ? 1 : 0, rr = r == null ? RR : r;
    return "M" + p[0].toFixed(1) + " " + p[1].toFixed(1) + "A" + rr + " " + rr + " 0 " + large + " 1 " + q[0].toFixed(1) + " " + q[1].toFixed(1);
  }
  function ring(parent) {
    return el("circle", { cx: RC[0], cy: RC[1], r: RR, class: "ring-l" }, parent);
  }
  // a server on the ring: a square node with its name outside the ring
  function node(parent, a, name, cls) {
    var g = el("g", cls ? { class: cls } : {}, parent), p = pt(a), q = pt(a, RR + 56);
    el("rect", { x: p[0] - 24, y: p[1] - 24, width: 48, height: 48, rx: 8, class: "nd-box" }, g);
    el("path", { d: "M" + (p[0] - 11) + " " + (p[1] - 6) + "H" + (p[0] + 11) + "M" + (p[0] - 11) + " " + (p[1] + 6) + "H" + (p[0] + 11), class: "nd-in" }, g);
    el("text", { x: q[0].toFixed(1), y: (q[1] + 10).toFixed(1), class: "lab-fg mid" }, g).textContent = name;
    return g;
  }
  function rdot(parent, a, cls) {
    var p = pt(a);
    return el("circle", { cx: p[0].toFixed(1), cy: p[1].toFixed(1), r: 10, class: cls || "kdot" }, parent);
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, t);
  }
  function show(tl, node, t, d) {
    tl.fromTo(node, { opacity: 0 }, { opacity: 1, duration: d || 0.25, immediateRender: false }, t);
  }
  function hide(tl, node, t, d) {
    tl.fromTo(node, { opacity: 1 }, { opacity: 0, duration: d || 0.25, immediateRender: false }, t);
  }
  function pulse(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  // swap a pill for another in the same place
  function swap(tl, a, b, t) {
    hide(tl, a, t - 0.15, 0.15);
    tl.fromTo(b, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, t);
  }
  return { server: server, wireTo: wireTo, dot: dot, pt: pt, arc: arc, ring: ring, node: node, rdot: rdot, pop: pop,
    show: show, hide: hide, pulse: pulse, swap: swap, ROWX: ROWX, ROWY: ROWY, RC: RC, RR: RR };
})();
