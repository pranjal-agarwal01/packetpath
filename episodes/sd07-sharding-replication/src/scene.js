// Episode 07's pictures: database cylinders. Replication = the same rows on every cylinder; sharding = each
// cylinder holds its own slice. White means "the thing being talked about".
var DB = (function () {
  var el = G.el;

  // a database drum: body, top ellipse, and either data rows or two bands; label underneath
  function cyl(parent, cx, top, w, h, o) {
    o = o || {};
    var g = el("g", o.cls ? { class: o.cls } : {}, parent), rx = w / 2, ry = Math.round(w * 0.16);
    el("path", { d: "M" + (cx - rx) + " " + top + "V" + (top + h) + "A" + rx + " " + ry + " 0 0 0 " + (cx + rx) + " " +
      (top + h) + "V" + top, class: "cyl" }, g);
    var rows = [];
    if (o.inner) {
      el("text", { x: cx, y: top + ry + (h - ry) / 2 + 12, class: "lab-fg mid" }, g).textContent = o.inner;
    } else if (o.rows) {
      var gap = (h - ry - 10) / (o.rows + 1);
      for (var i = 0; i < o.rows; i++) {
        var y = top + ry + 6 + gap * (i + 1);
        var d = "M" + (cx - rx * 0.52) + " " + y.toFixed(1) + "H" + (cx + rx * 0.52);
        el("path", { d: d, class: "drow" }, g);
        rows.push(el("path", { d: d, class: "drow-on", opacity: 0 }, g));
      }
    } else {
      [1, 2].forEach(function (k) {
        var y = top + h * k / 3;
        el("path", { d: "M" + (cx - rx) + " " + y + "A" + rx + " " + ry + " 0 0 0 " + (cx + rx) + " " + y, class: "cyl-band" }, g);
      });
    }
    el("ellipse", { cx: cx, cy: top, rx: rx, ry: ry, class: "cyl-top" }, g);
    if (o.label) el("text", { x: cx, y: top + h + ry + 42, class: o.dimLabel ? "lab mid" : "lab-fg mid" }, g).textContent = o.label;
    g.rows = rows;
    return g;
  }
  function card(parent, x, y, w, h, label) {
    var g = el("g", {}, parent);
    el("rect", { x: x - w / 2, y: y - h / 2, width: w, height: h, rx: 12, class: "card-fg" }, g);
    el("text", { x: x, y: y + 10, class: "lab-fg mid" }, g).textContent = label;
    return g;
  }
  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln-dim" }, parent);
  }
  function packet(parent) {
    var g = el("g", { opacity: 0 }, parent);
    G.solid(g, G.box(G.iso({ ox: 0, oy: 10, k: 1 }), [-10, 0, -10], [20, 20, 20]));
    return g;
  }
  // move a packet along points: legs = [[point, seconds], ...]; returns the end time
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
    el("circle", { r: 16, class: "x-c" }, i);
    el("path", { d: "M-6 -6L6 6M6 -6L-6 6", class: "x-m" }, i);
    return i;
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, t);
  }
  function pulse(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  // brighten a cylinder's rows (they start grey)
  function lightRows(tl, c, t) {
    c.rows.forEach(function (r, i) {
      tl.fromTo(r, { opacity: 0 }, { opacity: 1, duration: 0.2 }, t + i * 0.06);
    });
  }
  return { cyl: cyl, card: card, seg: seg, packet: packet, travel: travel, cross: cross, pop: pop, pulse: pulse,
    lightRows: lightRows };
})();
