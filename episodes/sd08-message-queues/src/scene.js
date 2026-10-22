// Episode 08's pictures: an app, a queue drawn as a rail of order tickets, and workers that take tickets
// off the front. The app never talks to the workers directly.
var QU = (function () {
  var el = G.el;

  function card(parent, x, y, w, h, label, cls) {
    var g = el("g", {}, parent);
    el("rect", { x: x - w / 2, y: y - h / 2, width: w, height: h, rx: 12, class: cls || "card-fg" }, g);
    if (label) el("text", { x: x, y: y + 10, class: "lab-fg mid" }, g).textContent = label;
    return g;
  }
  // a phone outline; lines = text lines shown on its screen
  function phone(parent, x, y, w, h, lines) {
    var g = el("g", {}, parent);
    el("rect", { x: x - w / 2, y: y - h / 2, width: w, height: h, rx: 18, class: "card-fg" }, g);
    el("path", { d: "M" + (x - 16) + " " + (y - h / 2 + 16) + "H" + (x + 16), class: "ln" }, g);
    (lines || []).forEach(function (t, i) {
      el("text", { x: x, y: y + 34 + i * 34, class: "lab-fg mid" }, g).textContent = t;
    });
    return g;
  }
  function check(parent, x, y, r) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g), s = (r || 18) / 16;
    el("circle", { r: r || 18, class: "chk-c" }, i);
    el("path", { d: "M" + (-7 * s) + " " + (0.5 * s) + "L" + (-2 * s) + " " + (5.5 * s) + "L" + (7.5 * s) + " " + (-5 * s), class: "chk-m" }, i);
    return i;
  }
  // a worker: a box with a small gear
  function worker(parent, x, y, cls) {
    var g = el("g", cls ? { class: cls } : {}, parent);
    el("rect", { x: x - 100, y: y - 48, width: 200, height: 96, rx: 12, class: "wk" }, g);
    el("circle", { cx: x - 62, cy: y, r: 15, class: "gear" }, g);
    el("circle", { cx: x - 62, cy: y, r: 5, class: "gear" }, g);
    for (var k = 0; k < 8; k++) {
      var a = k * Math.PI / 4, c = Math.cos(a), s = Math.sin(a);
      el("path", { d: "M" + (x - 62 + c * 15).toFixed(1) + " " + (y + s * 15).toFixed(1) + "L" + (x - 62 + c * 21).toFixed(1) + " " + (y + s * 21).toFixed(1), class: "gear" }, g);
    }
    var t = el("text", { x: x + 28, y: y + 10, class: "lab-fg mid" }, g);
    t.textContent = "WORKER";
    if (cls === "dead") t.setAttribute("data-layout-allow-overlap", "");
    return g;
  }
  // the queue: an outlined rail with a label underneath
  function rail(parent, x0, x1, y, label) {
    var g = el("g", {}, parent);
    el("rect", { x: x0, y: y - 46, width: x1 - x0, height: 92, rx: 12, class: "card" }, g);
    if (label !== false) el("text", { x: (x0 + x1) / 2, y: y + 88, class: "lab mid" }, g).textContent = label || "QUEUE";
    return g;
  }
  // an order ticket, centred on (x, y)
  function ticket(parent, x, y, o) {
    o = o || {};
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("rect", { x: -24, y: -32, width: 48, height: 64, rx: 6, class: "tkt" }, i);
    el("path", { d: "M-13 -14H13M-13 0H8M-13 14H11", class: "tkt-l" }, i);
    if (o.hidden) i.setAttribute("opacity", 0);
    return i;
  }
  // slide a ticket by (dx, dy) over d seconds at t
  function move(tl, node, from, to, t, d) {
    tl.fromTo(node, { x: from[0], y: from[1] }, { x: to[0], y: to[1], duration: d || 0.45, ease: "power2.inOut", immediateRender: false }, t);
  }
  function cross(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", { opacity: 0 }, g);
    el("circle", { r: 16, class: "x-c" }, i);
    el("path", { d: "M-6 -6L6 6M6 -6L-6 6", class: "x-m" }, i);
    return i;
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, t);
  }
  function show(tl, node, t, d) {
    tl.fromTo(node, { opacity: 0 }, { opacity: 1, duration: d || 0.2, immediateRender: false }, t);
  }
  function hide(tl, node, t, d) {
    tl.fromTo(node, { opacity: 1 }, { opacity: 0, duration: d || 0.2, immediateRender: false }, t);
  }
  function pulse(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  return { card: card, phone: phone, check: check, worker: worker, rail: rail, ticket: ticket, move: move, cross: cross,
    pop: pop, show: show, hide: hide, pulse: pulse };
})();
