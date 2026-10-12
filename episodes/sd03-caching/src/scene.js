// Episode 03's one picture, shared by every step panel so the eye learns it once:
// BROWSER -> SERVER, and from the server one fast branch up to the CACHE and one slow branch
// down to the DATABASE. Lines are drawn first and the shapes on top, so lines plug into them.
var CS = (function () {
  var el = G.el;
  var B = [200, 1215], SV = [470, 1223], CA = [790, 1068], DB = [790, 1352], ITEM = [790, 1030];

  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln-dim" }, parent);
  }

  function box(parent, ox, oy, at, size, cls) {
    var g = el("g", cls ? { class: cls } : {}, parent);
    G.wire(g, G.box(G.iso({ ox: ox, oy: oy, k: 1 }), at, size), { fill: true });
    return g;
  }

  function browser(parent) {
    var g = el("g", {}, parent);
    el("rect", { x: 125, y: 1160, width: 150, height: 112, rx: 10, class: "card" }, g);
    el("path", { d: "M125 1186H275", class: "ln" }, g);
    [143, 159, 175].forEach(function (x) { el("circle", { cx: x, cy: 1173, r: 4, class: "dotf" }, g); });
    el("path", { d: "M145 1212H255M145 1232H230M145 1252H245", class: "txtl" }, g);
    el("text", { x: 200, y: 1318, class: "lab mid" }, g).textContent = "BROWSER";
    return g;
  }

  function server(parent) {
    var g = el("g", {}, parent);
    box(g, SV[0], 1265, [-48, 0, -48], [96, 96, 96]);
    el("text", { x: SV[0], y: 1340, class: "lab mid" }, g).textContent = "SERVER";
    return g;
  }

  function cache(parent) {
    var g = el("g", {}, parent);
    box(g, CA[0], 1085, [-80, 0, -40], [160, 34, 80]);
    el("text", { x: CA[0], y: 1170, class: "lab-fg mid" }, g).textContent = "CACHE";
    var sub = el("text", { x: CA[0], y: 1204, class: "lab mid" }, g);
    sub.textContent = "in memory";
    return { g: g, sub: sub };
  }

  function database(parent) {
    var g = el("g", {}, parent), x = DB[0], rx = 72, ry = 20, top = 1300, bot = 1405;
    el("path", { d: "M" + (x - rx) + " " + top + "V" + bot + "A" + rx + " " + ry + " 0 0 0 " + (x + rx) + " " + bot + "V" + top,
      class: "cyl" }, g);
    el("ellipse", { cx: x, cy: top, rx: rx, ry: ry, class: "cyl-top" }, g);
    el("path", { d: "M" + (x - rx) + " " + (top + 35) + "A" + rx + " " + ry + " 0 0 0 " + (x + rx) + " " + (top + 35), class: "cyl-band" }, g);
    el("path", { d: "M" + (x - rx) + " " + (top + 70) + "A" + rx + " " + ry + " 0 0 0 " + (x + rx) + " " + (top + 70), class: "cyl-band" }, g);
    el("text", { x: x, y: 1462, class: "lab mid" }, g).textContent = "DATABASE";
    return g;
  }

  // the whole picture; opts.cache false leaves the cache out
  function scene(svg, opts) {
    opts = opts || {};
    var lines = el("g", {}, svg), top = el("g", {}, svg), r = { lines: lines };
    r.bLine = seg(lines, [275, B[1]], SV, "ln");
    r.dbLine = seg(lines, SV, DB, "ln-dim");
    r.dbLit = seg(lines, SV, DB, "ln-fg");
    r.dbLit.setAttribute("opacity", 0);
    if (opts.cache !== false) {
      r.caLine = seg(lines, SV, CA, "ln-dim");
      r.caLit = seg(lines, SV, CA, "ln-fg");
      r.caLit.setAttribute("opacity", 0);
    }
    r.browser = browser(top);
    r.server = server(top);
    r.db = database(top);
    if (opts.cache !== false) r.cache = cache(top);
    r.req = el("g", {}, svg);
    return r;
  }

  function packet(parent) {
    var g = el("g", { opacity: 0 }, parent);
    G.solid(g, G.box(G.iso({ ox: 0, oy: 10, k: 1 }), [-10, 0, -10], [20, 20, 20]));
    return g;
  }

  // move one packet along points; legs = [[point, seconds], ...]; returns the end time
  function travel(tl, r, start, legs, t) {
    var p = packet(r.req), at = t, from = start;
    tl.fromTo(p, { x: from[0], y: from[1], opacity: 0 }, { opacity: 1, duration: 0.08, immediateRender: false }, at);
    legs.forEach(function (leg) {
      tl.fromTo(p, { x: from[0], y: from[1] }, { x: leg[0][0], y: leg[0][1], duration: leg[1], ease: "power1.inOut", immediateRender: false }, at);
      at += leg[1]; from = leg[0];
    });
    tl.fromTo(p, { opacity: 1 }, { opacity: 0, duration: 0.1, immediateRender: false }, at - 0.05);
    return at;
  }

  // the stored copy sitting on the cache
  function item(parent) {
    var g = el("g", { opacity: 0 }, parent);
    G.solid(g, G.box(G.iso({ ox: ITEM[0], oy: ITEM[1] + 12, k: 1 }), [-13, 0, -13], [26, 26, 26]));
    return g;
  }

  function check(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", { opacity: 0 }, g);
    el("circle", { r: 16, class: "chk-c" }, i);
    el("path", { d: "M-7 0.5L-2 5.5L7.5 -5", class: "chk-m" }, i);
    return i;
  }

  function cross(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", { opacity: 0 }, g);
    el("circle", { r: 16, class: "x-c" }, i);
    el("path", { d: "M-6 -6L6 6M6 -6L-6 6", class: "x-m" }, i);
    return i;
  }

  function lit(tl, line, t, d) {
    tl.fromTo(line, { opacity: 0 }, { opacity: 1, duration: 0.1, immediateRender: false }, t);
    tl.fromTo(line, { opacity: 1 }, { opacity: 0, duration: 0.3, immediateRender: false }, t + d);
  }

  return { scene: scene, travel: travel, item: item, check: check, cross: cross, lit: lit, seg: seg, box: box,
    B: [275, B[1]], SV: SV, CA: CA, DB: [DB[0], 1320], ITEM: ITEM };
})();
