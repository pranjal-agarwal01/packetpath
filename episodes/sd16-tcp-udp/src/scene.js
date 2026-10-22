// Episode 16's picture: a SENDER and a RECEIVER joined by one wire. TCP packets are numbered white
// squares that land in the receiver's buffer row in order; UDP packets are the series' plain cubes.
var TU = (function () {
  var el = G.el;
  var SND = [200, 1310], RCV = [880, 1310], WY = 1268, WX0 = 250, WX1 = 830;
  var SLOT_Y = 1452, SLOTS = [520, 592, 664, 736];

  function box(parent, ox, oy, s, cls) {
    var g = el("g", cls ? { class: cls } : {}, parent);
    G.wire(g, G.box(G.iso({ ox: ox, oy: oy, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]), { fill: true });
    return g;
  }
  // sender, receiver and the wire between them
  function net(parent) {
    var g = el("g", {}, parent);
    el("path", { d: "M" + WX0 + " " + WY + "H" + WX1, class: "ln" }, g);
    box(g, SND[0], SND[1], 80);
    box(g, RCV[0], RCV[1], 80);
    el("text", { x: SND[0], y: SND[1] + 76, class: "lab-fg mid" }, g).textContent = "SENDER";
    el("text", { x: RCV[0], y: RCV[1] + 76, class: "lab-fg mid" }, g).textContent = "RECEIVER";
    return g;
  }
  // a numbered TCP packet, centred on (0, 0); place it with x/y tweens
  function pkt(parent, n, x, y) {
    var o = el("g", { transform: "translate(" + (x || 0) + " " + (y || 0) + ")" }, parent), g = el("g", {}, o);
    el("rect", { x: -25, y: -25, width: 50, height: 50, rx: 7, class: "pkt" }, g);
    if (n != null) el("text", { x: 0, y: 10, class: "pkt-t" }, g).textContent = n;
    return g;
  }
  function cube(parent) {
    var g = el("g", { opacity: 0 }, parent);
    G.solid(g, G.box(G.iso({ ox: 0, oy: 12, k: 1 }), [-11, 0, -11], [22, 22, 22]));
    return g;
  }
  // the receiver's buffer: four dashed squares under the wire, right side
  function slots(parent, n) {
    var g = el("g", {}, parent);
    SLOTS.slice(0, n || 4).forEach(function (x) {
      el("rect", { x: x - 28, y: SLOT_Y - 28, width: 56, height: 56, rx: 8, class: "slot" }, g);
    });
    return g;
  }
  // send packet node from the sender along the wire, then down into slot k (or to `to`)
  function send(tl, node, k, t, d, to) {
    d = d || 0.9;
    var end = to || [SLOTS[k], SLOT_Y];
    node.setAttribute("opacity", 0);
    tl.fromTo(node, { x: WX0, y: WY, opacity: 0 }, { opacity: 1, duration: 0.08, immediateRender: false }, t);
    // along the wire to above its slot, then straight down into it
    tl.fromTo(node, { x: WX0, y: WY }, { x: end[0], y: WY, duration: d * 0.7, ease: "power1.inOut", immediateRender: false }, t);
    tl.fromTo(node, { x: end[0], y: WY }, { x: end[0], y: end[1], duration: d * 0.3, ease: "power2.out", immediateRender: false }, t + d * 0.7);
    return t + d;
  }
  function cross(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", { opacity: 0 }, g);
    el("circle", { r: 18, class: "x-c" }, i);
    el("path", { d: "M-7 -7L7 7M7 -7L-7 7", class: "x-m" }, i);
    return i;
  }
  // a packet lost halfway: it reaches the middle of the wire, an X appears, it drops and fades
  function lose(tl, parent, node, t, d) {
    d = d || 0.45;
    var x = cross(parent, 540, WY - 52);
    node.setAttribute("opacity", 0);
    tl.fromTo(node, { x: WX0, y: WY, opacity: 0 }, { opacity: 1, duration: 0.08, immediateRender: false }, t);
    tl.fromTo(node, { x: WX0, y: WY }, { x: 540, y: WY, duration: d, ease: "power1.in", immediateRender: false }, t);
    tl.fromTo(node, { y: WY, opacity: 1 }, { y: WY + 80, opacity: 0, duration: 0.5, ease: "power2.in", immediateRender: false }, t + d);
    tl.fromTo(x, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)", immediateRender: false }, t + d);
    return x;
  }
  // a handshake arrow between sender and receiver at height y, with a label pill on it
  function shake(parent, y, dir, label) {
    var g = el("g", {}, parent), a = dir > 0 ? 280 : 800, b = dir > 0 ? 800 : 280;
    g.line = el("path", { d: "M" + a + " " + y + "H" + b, class: "ln-fg" }, g);
    g.head = G.arrowHead(g, b, y, dir > 0 ? 0 : Math.PI);
    g.tag = G.pill(g, 540, y, label, { align: "mid", size: 24, h: 38 });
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
  return { box: box, net: net, pkt: pkt, cube: cube, slots: slots, send: send, cross: cross, lose: lose, shake: shake,
    pop: pop, pulse: pulse, WY: WY, WX0: WX0, SLOTS: SLOTS, SLOT_Y: SLOT_Y };
})();
