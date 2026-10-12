import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

EP = "sd05-sql-vs-nosql"

SCENE = r'''// Episode 05's pictures: SQL tables (rows, columns, joins) and NoSQL documents (flexible fields, spread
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
    var g = el("g", {}, parent), h = 70 + lines.length * 44;
    if (title) el("text", { x: x, y: y - 16, class: "lab-fg" }, g).textContent = title;
    el("rect", { x: x, y: y, width: w, height: h, rx: 10, class: "card" }, g);
    el("text", { x: x + 18, y: y + 42, class: "cell-fg" }, g).textContent = "{";
    var ls = lines.map(function (l, i) {
      var t = el("text", { x: x + 44, y: y + 84 + i * 44, class: "cell" }, g);
      t.textContent = l;
      return t;
    });
    el("text", { x: x + 18, y: y + h - 14, class: "cell-fg" }, g).textContent = "}";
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
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): SQL vs NoSQL side by side. Pick by reason, not habit.", css='''        .big { font: 600 60px "Geist Mono", monospace; fill: #f2f2f0; text-anchor: middle; letter-spacing: 0.02em; }
''', body='''
          var L = el("g", {}, svg), R = el("g", {}, svg);
          el("text", { x: 300, y: 1070, class: "big" }, L).textContent = "SQL";
          SQ.table(L, 190, 1120, [70, 150], ["id", "name"], [["1", "Asha"], ["2", "Ravi"], ["3", "Meera"]]);
          el("text", { x: 780, y: 1070, class: "big" }, R).textContent = "NoSQL";
          SQ.doc(R, 650, 1120, 270, ["name: Asha", "plan: pro", "tags: [..]"]);
          var vs = G.pill(svg, 540, 1235, "VS", { align: "mid", size: 30 });
          var how = G.pill(svg, 540, 1462, "HOW DO YOU PICK?", { align: "mid", size: 32, h: 60 });
          SQ.pulse(tl, L, C.sql, 1.05);
          SQ.pulse(tl, R, C.nosql, 1.05);
          SQ.pulse(tl, how, C.rule);
''')
FR["02-tables"] = dict(note="SQL: tables, rows and columns, with a fixed shape.", body='''
          var t = SQ.table(svg, 200, 1060, [120, 300, 260], ["id", "name", "city"],
            [["1", "Asha", "Pune"], ["2", "Ravi", "Delhi"], ["3", "Meera", "Goa"]], "USERS");
          t.rows.forEach(function (r, i) {
            tl.fromTo(r.hi, { opacity: 0 }, { opacity: 1, duration: 0.15 }, C.rows + i * 0.12);
            tl.fromTo(r.hi, { opacity: 1 }, { opacity: 0, duration: 0.3, immediateRender: false }, C.rows + 0.5 + i * 0.12);
          });
          t.hcells.forEach(function (h, i) { SQ.pulse(tl, h, C.columns + i * 0.1, 1.15); });
          var fixed = G.pill(svg, 540, 1440, "FIXED SHAPE · SCHEMA", { align: "mid", size: 28 });
          SQ.pop(tl, fixed, C.fixed - 0.05);
''')
FR["03-joins"] = dict(note="Tables link to each other, so one query can join users to their orders.", body='''
          var lines = el("g", {}, svg);
          var u = SQ.table(svg, 130, 1060, [90, 200], ["id", "name"], [["1", "Asha"], ["2", "Ravi"]], "USERS");
          var o = SQ.table(svg, 560, 1060, [150, 210], ["order", "user_id"], [["501", "1"], ["502", "2"], ["503", "1"]], "ORDERS");
          // order rows 501 and 503 point at user 1
          var links = [[0, 0], [2, 0], [1, 1]].map(function (p) {
            var oy = 1060 + 58 * (p[0] + 1) + 29, uy = 1060 + 58 * (p[1] + 1) + 29;
            return el("path", { d: "M720 " + oy + "C640 " + oy + " 500 " + uy + " 420 " + uy, class: p[1] === 0 ? "ln-fg" : "ln-dim", fill: "none" }, lines);
          });
          links.forEach(function (l, i) { G.draw(tl, l, C.link + i * 0.12, 0.45); });
          [u.rows[0], o.rows[0], o.rows[2]].forEach(function (r, i) {
            tl.fromTo(r.hi, { opacity: 0 }, { opacity: 1, duration: 0.2 }, C.join + i * 0.08);
          });
          var res = G.pill(svg, 540, 1440, "JOIN: Asha → orders 501, 503", { align: "mid", size: 28 });
          SQ.pop(tl, res, C.orders - 0.1);
''')
FR["04-docs"] = dict(note="NoSQL documents: each holds the fields it needs, and the shape can change.", body='''
          var a = SQ.doc(svg, 140, 1060, 340, ["name: Asha", "city: Pune"], "DOCUMENT 1");
          var b = SQ.doc(svg, 560, 1060, 360, ["name: Ravi", "plan: pro", "tags: [admin]"], "DOCUMENT 2");
          var extra = el("text", { x: 604, y: 1060 + 84 + 3 * 44, class: "cell-fg", opacity: 0 }, svg);
          extra.textContent = "+ new field";
          SQ.pulse(tl, a, C.document, 1.04);
          b.lines.forEach(function (l, i) { tl.fromTo(l, { opacity: 0.35 }, { opacity: 1, duration: 0.2 }, C.fields + i * 0.12); });
          tl.fromTo(extra, { opacity: 0, x: -10 }, { opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }, C.change - 0.1);
          var flex = G.pill(svg, 540, 1440, "FLEXIBLE SHAPE", { align: "mid", size: 28 });
          SQ.pop(tl, flex, C.shape - 0.05);
''')
FR["05-scale"] = dict(note="Many NoSQL databases spread data across lots of machines.", body='''
          var top = el("g", {}, svg), req = el("g", {}, svg);
          var xs = [250, 430, 610, 790];
          xs.forEach(function (x, i) {
            SQ.box(top, x, 1360, 80);
            el("text", { x: x, y: 1418, class: "lab mid" }, top).textContent = "NODE " + (i + 1);
          });
          // a stack of documents at the top, dealt out to the machines
          var stack = [];
          for (var k = 0; k < 8; k++) {
            var d = el("g", {}, svg);
            el("rect", { x: 500, y: 1050, width: 80, height: 96, rx: 8, class: "card-fg" }, d);
            el("path", { d: "M514 1080H566M514 1100H556M514 1120H562", class: "txtl" }, d);
            stack.push(d);
          }
          stack.forEach(function (d, k) {
            var x = xs[k % 4] - 540, t = C.spread - 0.2 + k * 0.16;
            tl.fromTo(d, { x: 0, y: 0, scale: 1, transformOrigin: "50% 50%" },
              { x: x, y: 230, scale: 0.45, duration: 0.5, ease: "power2.inOut", immediateRender: false }, t);
            tl.fromTo(d, { opacity: 1 }, { opacity: 0, duration: 0.15, immediateRender: false }, t + 0.45);
          });
          var out = G.pill(svg, 540, 1462, "SCALE OUT · MANY MACHINES", { align: "mid", size: 28 });
          SQ.pop(tl, out, C.machines - 0.1);
''')
FR["06-pick"] = dict(note="The rule of thumb: money and orders -> SQL; huge scale, changing shape -> NoSQL.", css='''        .colh { font: 600 44px "Geist Mono", monospace; fill: #f2f2f0; text-anchor: middle; }
        .item { font: 500 30px "Geist", sans-serif; fill: #c9c9c7; }
''', body='''
          function col(x, title, items) {
            var g = el("g", {}, svg);
            el("rect", { x: x, y: 1040, width: 360, height: 330, rx: 12, class: "card" }, g);
            el("text", { x: x + 180, y: 1105, class: "colh" }, g).textContent = title;
            var its = items.map(function (t, i) {
              var e = el("text", { x: x + 30, y: 1180 + i * 56, class: "item" }, g);
              e.textContent = "• " + t;
              return e;
            });
            return { g: g, its: its };
          }
          var L = col(130, "SQL", ["money, payments", "orders", "every row must add up"]);
          var R = col(580, "NoSQL", ["huge scale", "shape keeps changing", "spread across machines"]);
          [L, R].forEach(function (c) { c.its.forEach(function (e) { e.setAttribute("opacity", 0.25); }); });
          [[L.its[0], C.money], [L.its[1], C.orders], [L.its[2], C.add], [R.its[0], C.huge], [R.its[1], C.changing], [R.its[2], C.changing + 0.4]]
            .forEach(function (p) { tl.fromTo(p[0], { opacity: 0.25 }, { opacity: 1, duration: 0.25, immediateRender: false }, p[1] - 0.1); });
          var a = G.pill(svg, 310, 1430, "PICK SQL", { align: "mid", size: 28 });
          var b = G.pill(svg, 760, 1430, "PICK NoSQL", { align: "mid", size: 28 });
          SQ.pop(tl, a, C.sql - 0.05);
          SQ.pop(tl, b, C.nosql - 0.05);
''')

CSS = '''
.hdr { fill: #1a1a19; stroke: #8c8c8a; stroke-width: 2.4; }
.hdr-t { font: 600 28px "Geist Mono", monospace; fill: #f2f2f0; letter-spacing: 0.04em; }
.cell { font: 400 28px "Geist Mono", monospace; fill: #b9b9b7; }
.cell-fg { font: 500 28px "Geist Mono", monospace; fill: #f2f2f0; }
.grid { stroke: #3c3c3a; stroke-width: 2; fill: none; }
.row-hi { fill: none; stroke: #f2f2f0; stroke-width: 3; }
.txtl { stroke: #5e5e5c; stroke-width: 6; stroke-linecap: round; fill: none; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"stop": "stop", "sql": "sql", "nosql": "nosql", "habit": "habit", "rule": "rule"}, {}),
    ("f02-tables", "02-tables.html", {"tables": "tables", "rows": "rows", "columns": "columns", "fixed": "fixed",
                                      "shape": "shape"}, {}),
    ("f03-joins", "03-joins.html", {"link": "link", "query": "query", "join": "join", "orders": "orders"}, {}),
    ("f04-docs", "04-docs.html", {"document": "document", "fields": "fields", "shape": "shape", "change": "change"}, {}),
    ("f05-scale", "05-scale.html", {"many": "many", "spread": "spread", "machines": "machines"}, {}),
    ("f06-pick", "06-pick.html", {"money": "money", "orders": "orders", "add": "add", "sql": "sql", "huge": "huge",
                                  "changing": "changing", "nosql": "nosql"}, {}),
    ("f07-recap", "07-recap.html", {"tables": "tables", "joins": "joins", "documents": "documents", "scale": "scale",
                                    "why": "why"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow", "six": "six"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"sql", "nosql", "habit", "rule"},
    {"tables", "rows", "columns", "fixed", "shape"},
    {"link", "join", "users", "orders"},
    {"nosql", "document", "fields", "shape", "change"},
    {"spread", "machines"},
    {"money", "orders", "sql", "huge", "scale", "nosql"},
    {"tables", "joins", "flexible", "documents", "scale", "why"},
    {"save", "follow", "part", "six"},
]

EPISODE = "05"
STAGES = ["TABLES", "JOINS", "DOCS", "SCALE", "PICK"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
# Step tag per frame (the recap and close share one).
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(STAGES)] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("tables", 0), ("joins", 1), ("documents", 2), ("scale", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["TABLES + JOINS", "FLEXIBLE DOCUMENTS", "SCALE OUT"], ["tables", "documents", "scale"],
            "SAY WHY, NOT JUST WHICH", "why")
write_close(EP, 6, "six")
configure_build(EP, CONFIG)
add_css(EP, CSS)
print("ep05 templates written")
