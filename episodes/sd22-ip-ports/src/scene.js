// Episode 22's picture: your LAPTOP with three apps (BROWSER, SPOTIFY, WHATSAPP) on one IP address, a
// BUILDING for the analogy (the IP is the street address, the port the flat number), and a SERVER on port 443.
// Steps 3-5 share one layout: laptop on the left, server on the right, joined at the browser's row.
var PT = (function () {
  var el = G.el;
  var APPS = ["BROWSER", "SPOTIFY", "WHATSAPP"];
  // (build.py joins this file into one line: comments go on their own lines, never after code)
  // laptop screen (top-left corner, size); app tiles (inset, width, height, gap); the browser row, where the
  // connection leaves; the server cube (centre, size); the right end and width of the server's ":443" chip
  var LX = 110, LY = 1110, SW = 340, SH = 240;
  var TX = 20, TW = 300, TH = 62, TG = 8;
  var ROWY = LY + 19 + TH / 2;
  var SX = 850, SY = 1180, SS = 100;
  var SPX = 776, PW = 4 * 24 * 0.64 + 24;
  // the building: base centre on screen, footprint, height, floor lines (ground floor 0-70, then three floors)
  var BX = 580, BY = 1370, BW = 210, BD = 120, BH = 250, FL = [70, 130, 190, 250];
  var BP = G.iso({ ox: BX, oy: BY, k: 1 });

  // a pill sized for Geist Mono (0.6em advance plus 0.04em tracking); cls: "nc" filled, "nc-o" outline, "nc-d" dim
  function chip(parent, x, y, text, o) {
    o = o || {};
    var size = o.size || 26, pad = o.pad == null ? 14 : o.pad, h = o.h || 42, cls = o.cls || "nc";
    var w = Math.max(o.minw || 0, text.length * size * 0.64 + 2 * pad);
    var x0 = o.align === "mid" ? x - w / 2 : o.align === "end" ? x - w : x;
    var g = el("g", {}, parent);
    el("rect", { x: x0.toFixed(1), y: y - h / 2, width: w.toFixed(1), height: h, rx: 7, class: cls }, g);
    var t = el("text", { x: (x0 + w / 2).toFixed(1), y: (y + size * 0.36).toFixed(1), class: cls + "-t mid", style: "font-size:" + size + "px" }, g);
    t.textContent = text;
    g.w = w; g.x0 = x0;
    return g;
  }
  // a number that starts dim (or outlined) and lights on cue: two chips in one place, crossfaded
  function num(parent, x, y, text, o) {
    o = o || {};
    var g = el("g", {}, parent);
    var d = chip(g, x, y, text, Object.assign({}, o, { cls: o.base || "nc-d" }));
    var l = chip(g, x, y, text, Object.assign({}, o, { cls: "nc" }));
    l.setAttribute("opacity", 0);
    [d, l].forEach(function (c) { c.querySelector("text").setAttribute("data-layout-allow-overlap", ""); });
    g.dim = d; g.lit = l; g.x0 = d.x0; g.w = d.w;
    return g;
  }
  // an app tile; g.lit is its lit (filled) state, hidden until it lights
  function tile(parent, x, y, name, dim) {
    var g = el("g", dim ? { opacity: 0.35 } : {}, parent);
    el("rect", { x: x, y: y, width: TW, height: TH, rx: 10, class: "tile" }, g);
    el("text", { x: x + 18, y: y + TH / 2 + 8.5, class: "tile-t" }, g).textContent = name;
    var lit = el("g", { opacity: 0 }, g);
    el("rect", { x: x, y: y, width: TW, height: TH, rx: 10, class: "tile-lit" }, lit);
    var lt = el("text", { x: x + 18, y: y + TH / 2 + 8.5, class: "tile-lt", "data-layout-allow-overlap": "" }, lit);
    lt.textContent = name;
    g.lit = lit;
    return g;
  }
  // the laptop: screen with the three app tiles stacked, and its base; o.dim marks dim tiles
  function laptop(parent, x, y, o) {
    o = o || {};
    var g = el("g", {}, parent);
    el("rect", { x: x, y: y, width: SW, height: SH, rx: 14, class: "card-fg" }, g);
    el("path", { d: "M" + (x - 24) + " " + (y + SH + 16) + "H" + (x + SW + 24) + "L" + (x + SW + 10) + " " + (y + SH) +
      "H" + (x - 10) + "Z", class: "card-fg" }, g);
    var tiles = APPS.map(function (name, k) {
      return tile(g, x + TX, y + 19 + k * (TH + TG), name, o.dim && o.dim[k]);
    });
    return { g: g, tiles: tiles };
  }
  // where tile k's port chip sits (its right end and row centre), in the steps 3-5 layout
  function portXY(k) { return [LX + TX + TW - 12, LY + 19 + k * (TH + TG) + TH / 2]; }
  function portChip(parent, k, text, cls) {
    var p = portXY(k);
    return chip(parent, p[0], p[1], text, { align: "end", size: 24, h: 38, pad: 12, cls: cls });
  }
  // the server: a wireframe cube on the right, labelled
  function server(parent) {
    var g = el("g", {}, parent);
    var B = G.box(G.iso({ ox: SX, oy: SY + SS * 0.45, k: 1 }), [-SS / 2, 0, -SS / 2], [SS, SS, SS]);
    G.wire(el("g", {}, g), B, { fill: true });
    el("text", { x: SX, y: SY + 120, class: "lab-fg mid" }, g).textContent = "SERVER";
    return g;
  }
  function srvPort(parent, cls) {
    return chip(parent, SPX, ROWY, ":443", { align: "end", size: 24, h: 38, pad: 12, cls: cls || "nc-o" });
  }
  // the connection: laptop screen edge to the server's port chip, at the browser's row
  function link(parent, cls) {
    return el("path", { d: "M" + (LX + SW) + " " + ROWY + "H" + (SPX - PW).toFixed(1), class: cls || "ln-fg" }, parent);
  }
  // the building: a tall wireframe block, three floors of windows over a ground-floor door
  function building(parent) {
    var g = el("g", {}, parent);
    G.wire(g, G.box(BP, [-BW / 2, 0, -BD / 2], [BW, BH, BD]), { fill: true });
    var d = "";
    function quad(pts) { d += G.poly(pts.map(BP)); }
    for (var f = 0; f < 3; f++) {
      var y0 = FL[f] + 16, y1 = FL[f + 1] - 16;
      [-62, 0, 62].forEach(function (x) {
        quad([[x - 17, y0, BD / 2], [x + 17, y0, BD / 2], [x + 17, y1, BD / 2], [x - 17, y1, BD / 2]]);
      });
      [-28, 28].forEach(function (z) {
        quad([[BW / 2, y0, z - 14], [BW / 2, y0, z + 14], [BW / 2, y1, z + 14], [BW / 2, y1, z - 14]]);
      });
    }
    el("path", { d: d, class: "win" }, g);
    var dd = [[-20, 0, BD / 2], [-20, 50, BD / 2], [20, 50, BD / 2], [20, 0, BD / 2]].map(BP);
    el("path", { d: "M" + dd.map(function (p) { return p[0].toFixed(1) + " " + p[1].toFixed(1); }).join("L"), class: "door" }, g);
    return g;
  }
  // the street address: a plate on the left, its leader ending at the door (dim: drawn grey, as context)
  function plate(parent, text, dim) {
    var g = el("g", {}, parent), p = BP([-20, 25, BD / 2]);
    chip(g, p[0] - 110, p[1], text, { align: "end", size: 28, h: 48, cls: dim ? "nc-d" : "nc" });
    el("path", { d: "M" + (p[0] - 108).toFixed(1) + " " + p[1].toFixed(1) + "H" + (p[0] - 8).toFixed(1), class: dim ? "ln-dim" : "ln-fg" }, g);
    el("circle", { cx: (p[0] - 4).toFixed(1), cy: p[1].toFixed(1), r: 5, class: dim ? "dotf" : "fg" }, g);
    return g;
  }
  // the flat numbers: one callout per floor, fanned out from the building's right edge, bottom to top
  function flats(parent, names) {
    var mid = BP([BW / 2, (FL[1] + FL[2]) / 2, -BD / 2])[1];
    return names.map(function (n, f) {
      var p = BP([BW / 2, (FL[f] + FL[f + 1]) / 2, -BD / 2]), y = mid + (1 - f) * 70, g = el("g", {}, parent);
      el("path", { d: "M" + (p[0] + 4).toFixed(1) + " " + p[1].toFixed(1) + "L794 " + y.toFixed(1), class: "ln" }, g);
      el("circle", { cx: p[0].toFixed(1), cy: p[1].toFixed(1), r: 4, class: "dotf" }, g);
      g.n = num(g, 800, y, n, { size: 30, h: 46, minw: 104, base: "nc-o" });
      return g;
    });
  }
  // an empty port slot (dashed), before the computer picks a number
  function slot(parent, k) {
    var p = portXY(k), w = 6 * 24 * 0.64 + 24, g = el("g", {}, parent);
    el("rect", { x: (p[0] - w).toFixed(1), y: p[1] - 19, width: w.toFixed(1), height: 38, rx: 7, class: "pslot" }, g);
    var t = el("text", { x: (p[0] - w / 2).toFixed(1), y: p[1] + 9, class: "pslot-t", "data-layout-allow-overlap": "" }, g);
    t.textContent = ":?";
    return g;
  }
  // the reply: the series' solid cube with its port tag riding above it
  function parcel(parent, tag) {
    var g = el("g", { opacity: 0 }, parent);
    G.solid(g, G.box(G.iso({ ox: 0, oy: 10, k: 1 }), [-10, 0, -10], [20, 20, 20]));
    g.tag = chip(g, 0, -36, tag, { align: "mid", size: 22, h: 34, pad: 10 });
    return g;
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, t);
  }
  function popIn(tl, node, t) {
    tl.fromTo(node, { opacity: 0, scale: 0.6, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, t);
  }
  function pulse(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  function light(tl, n, t) {
    tl.fromTo(n.lit, { opacity: 0 }, { opacity: 1, duration: 0.25, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(n.dim, { opacity: 1 }, { opacity: 0, duration: 0.25, immediateRender: false }, t);
    pulse(tl, n, t, 1.08);
  }
  return { chip: chip, num: num, laptop: laptop, portXY: portXY, portChip: portChip, server: server, srvPort: srvPort,
    link: link, building: building, plate: plate, flats: flats, slot: slot, parcel: parcel, pop: pop, popIn: popIn,
    pulse: pulse, light: light, LX: LX, LY: LY, SW: SW, SH: SH, ROWY: ROWY, SX: SX, SPX: SPX, PW: PW };
})();
