// Episode 05's pictures: SQL tables (rows, columns, joins) and NoSQL documents (flexible fields, spread
// across machines). Mono text on dark cards; white means "the thing being talked about".
var SQ = (function () {
  var el = G.el;

  // a table: widths per column, header labels, rows of cell text; returns rows and header cells
  function table(parent, x, y, widths, header, rows, title) {
    var g = el("g", {}, parent), W = widths.reduce(function (a, b) { return a + b; }, 0), H = 58;
    if (title) el("text", { x: x, y: y - 16, class: "lab-fg" }, g).textContent = title;
    el("rect", { x: x, y: y, width: W, height: H * (rows.length + 1), rx: 8, class: "card" }, g);
    el("rect", { x: x, y: y, width: W, height: H, rx: 8, class: "hdr" }, g);
    var hcells = [], cx = x;
    header.forEach(function (h, i) {
      var t = el("text", { x: cx + 18, y: y + 38, class: "hdr-t" }, g);
      t.textContent = h; hcells.push(t);
      if (i) el("path", { d: "M" + cx + " " + (y + H) + "V" + (y + H * (rows.length + 1)), class: "grid" }, g);
      cx += widths[i];
    });
    var rg = rows.map(function (r, j) {
      var row = el("g", {}, g), ry = y + H * (j + 1);
      el("path", { d: "M" + x + " " + ry + "H" + (x + W), class: "grid" }, row);
      var hi = el("rect", { x: x + 2, y: ry + 2, width: W - 4, height: H - 4, rx: 4, class: "row-hi", opacity: 0 }, row);
      var px = x;
      r.forEach(function (c, i) {
        el("text", { x: px + 18, y: ry + 38, class: "cell" }, row).textContent = c;
        px += widths[i];
      });
      row.hi = hi;
      return row;
    });
    return { g: g, rows: rg, hcells: hcells, W: W, H: H };
  }

  // a document card: lines of "key: value" text inside braces
  function doc(parent, x, y, w, lines, title) {
    var g = el("g", {}, parent), h = 96 + lines.length * 44;
    if (title) el("text", { x: x, y: y - 16, class: "lab-fg" }, g).textContent = title;
    el("rect", { x: x, y: y, width: w, height: h, rx: 10, class: "card" }, g);
    el("text", { x: x + 18, y: y + 42, class: "cell-fg" }, g).textContent = "{";
    var ls = lines.map(function (l, i) {
      var t = el("text", { x: x + 44, y: y + 84 + i * 44, class: "cell" }, g);
      t.textContent = l;
      return t;
    });
    el("text", { x: x + 18, y: y + h - 20, class: "cell-fg" }, g).textContent = "}";
    g.lines = ls;
    return g;
  }

  function box(parent, ox, oy, s, cls) {
    var g = el("g", cls ? { class: cls } : {}, parent);
    G.wire(g, G.box(G.iso({ ox: ox, oy: oy, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]), { fill: true });
    return g;
  }

  function pulse(tl, node, t, s) {
    s = s || 1.12;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }

  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, t);
  }

  return { table: table, doc: doc, box: box, pulse: pulse, pop: pop };
})();
