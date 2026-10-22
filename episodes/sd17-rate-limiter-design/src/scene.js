// Episode 17's picture: a CLIENT on the left, three SERVERS on the right, and between them the one
// place a rate limiter belongs: the API GATEWAY every request passes through.
var RL = (function () {
  var el = G.el;
  var CLI = [190, 1290], MID = [500, 1290], SX = 850, SY = [1175, 1305, 1435];

  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln-dim" }, parent);
  }
  function box(parent, ox, oy, s, cls) {
    var g = el("g", cls ? { class: cls } : {}, parent);
    G.wire(g, G.box(G.iso({ ox: ox, oy: oy, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]), { fill: true });
    return g;
  }
  function phone(parent) {
    var g = el("g", {}, parent), x = CLI[0], y = CLI[1];
    el("rect", { x: x - 48, y: y - 78, width: 96, height: 156, rx: 16, class: "card-fg" }, g);
    el("path", { d: "M" + (x - 16) + " " + (y + 60) + "H" + (x + 16), class: "ln" }, g);
    el("text", { x: x, y: y + 120, class: "lab-fg mid" }, g).textContent = "CLIENT";
    return g;
  }
  function servers(parent) {
    var g = el("g", {}, parent);
    SY.forEach(function (y) { box(g, SX, y, 56); });
    el("text", { x: SX, y: 1098, class: "lab-fg mid" }, g).textContent = "SERVERS";
    return g;
  }
  function srvIn(k) { return [SX - 38, SY[k] - 18]; }
  // the wires: client -> middle, middle -> each server
  function wires(parent, cls) {
    var g = el("g", {}, parent);
    seg(g, [CLI[0] + 54, CLI[1]], [MID[0] - 60, MID[1]], cls || "ln");
    [0, 1, 2].forEach(function (k) { seg(g, [MID[0] + 50, MID[1] - 10], srvIn(k), cls || "ln"); });
    return g;
  }
  // the empty place in the middle: a dashed square with a question mark
  function slot(parent) {
    var g = el("g", {}, parent);
    el("rect", { x: MID[0] - 60, y: MID[1] - 60, width: 120, height: 120, rx: 14, class: "slot" }, g);
    el("text", { x: MID[0], y: MID[1] + 24, class: "qm" }, g).textContent = "?";
    return g;
  }
  function gateway(parent) {
    var g = el("g", {}, parent);
    box(g, MID[0], MID[1] + 44, 84);
    el("text", { x: MID[0], y: MID[1] + 120, class: "lab-fg mid" }, g).textContent = "API GATEWAY";
    return g;
  }
  function net(parent, middle) {
    var g = el("g", {}, parent);
    wires(g, middle === "slot" ? "ln-dim" : "ln");
    phone(g);
    servers(g);
    if (middle === "slot") g.mid = slot(g);
    if (middle === "gateway") g.mid = gateway(g);
    return g;
  }
  function chip(parent, x, y, text, o) {
    return G.pill(parent, x, y, text, Object.assign({ align: "mid", size: 24, h: 40 }, o || {}));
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
  function cross(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", { opacity: 0 }, g);
    el("circle", { r: 18, class: "x-c" }, i);
    el("path", { d: "M-7 -7L7 7M7 -7L-7 7", class: "x-m" }, i);
    return i;
  }
  // a small token bucket (Episode 06's), with n tokens, centred on (x, y)
  function bucket(parent, x, y, n) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent);
    el("path", { d: "M-58 -46L-46 46Q-45 52 -38 52H38Q45 52 46 46L58 -46", class: "bkt" }, g);
    el("path", { d: "M-64 -46H64", class: "bkt-rim" }, g);
    [[-24, 30], [0, 30], [24, 30], [-12, 8], [12, 8]].slice(0, n).forEach(function (p) {
      el("circle", { cx: p[0], cy: p[1], r: 11, class: "tok" }, g);
      el("circle", { cx: p[0], cy: p[1], r: 6, class: "tok-in" }, g);
    });
    return g;
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, t);
  }
  function pulse(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  return { seg: seg, box: box, phone: phone, servers: servers, srvIn: srvIn, wires: wires, slot: slot, gateway: gateway,
    net: net, chip: chip, packet: packet, travel: travel, cross: cross, bucket: bucket, pop: pop, pulse: pulse,
    CLI: CLI, MID: MID, SX: SX, SY: SY };
})();
