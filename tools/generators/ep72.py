import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd72-db-indexes"

# Database indexes: full table scan without one; a B-tree index (the default in PostgreSQL and InnoDB) keeps keys
# sorted with pointers to rows; high fan-out keeps it a few levels deep; every write also updates the index.
SCENE = KIT + r'''// Episode 72's pictures: the table as a stack of row stripes, the index as a sorted column, the B-tree as small node boxes.
var IX = (function () {
  var el = G.el;
  // a table of n row stripes from (x0, y0); g.rows holds the stripes
  function table(parent, x0, y0, w, n, gap) {
    var g = el("g", {}, parent), rows = [];
    gap = gap || 34;
    for (var i = 0; i < n; i++) rows.push(el("rect", { x: x0, y: y0 + i * gap, width: w, height: gap - 10, rx: 6, class: "card" }, g));
    g.rows = rows;
    return g;
  }
  // a B-tree: root, 3 children, 9 leaves; returns {root, mid, leaf} groups and node centres
  function tree(parent, cx, y0) {
    var g = el("g", {}, parent), root = el("g", {}, g), mid = el("g", {}, g), leaf = el("g", {}, g);
    var nb = function (p, x, y, w) { return el("rect", { x: x - w / 2, y: y - 22, width: w, height: 44, rx: 8, class: "card-fg" }, p); };
    nb(root, cx, y0, 200);
    var mx = [cx - 300, cx, cx + 300];
    mx.forEach(function (x, i) {
      K.seg(mid, [cx - 60 + i * 60, y0 + 22], [x, y0 + 118], "ln");
      nb(mid, x, y0 + 140, 160);
      [-1, 0, 1].forEach(function (k) {
        var lx = x + k * 92;
        K.seg(leaf, [x + k * 50, y0 + 162], [lx, y0 + 258], "ln");
        nb(leaf, lx, y0 + 280, 70);
      });
    });
    return { g: g, root: root, mid: mid, leaf: leaf, mx: mx };
  }
  return { table: table, tree: tree };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): finding one user in ten million rows can mean reading every row. An index fixes that.", body='''
          var t = IX.table(svg, 200, 995, 680, 9);
          var hit = el("rect", { x: 200, y: 1131, width: 680, height: 24, rx: 6, class: "pill" }, svg);
          K.txt(svg, 540, 1330, "10,000,000 ROWS", "lab-fg mid");
          var p = G.pill(svg, 540, 1420, "AN INDEX FIXES THAT", { align: "mid", size: 30, h: 54 });
          K.punch(tl, hit, C.user - 0.05, 1.04);
          K.punch(tl, t, C.every - 0.05, 1.03);
          K.punch(tl, p, C.index - 0.05, 1.06);
''')
FR["02-scan"] = dict(note="Without one, the database scans the whole table, row by row.", body='''
          var t = IX.table(svg, 200, 980, 680, 9);
          K.pop(tl, t, C.database - 0.15);
          var sc = el("rect", { x: 186, y: 974, width: 708, height: 36, rx: 8, class: "k-dash", opacity: 0 }, svg);
          tl.fromTo(sc, { opacity: 0 }, { opacity: 1, duration: 0.15 }, K.at(C.scans - 0.1));
          tl.fromTo(sc, { y: 0 }, { y: 272, duration: 1.8, ease: "none", immediateRender: false }, K.at(C.scans));
          K.pop(tl, G.pill(svg, 540, 1400, "READS EVERY ROW", { align: "mid", size: 30, h: 54, outline: true }), C.row - 0.12);
''')
FR["03-sorted"] = dict(note="An index is a sorted copy of a column, pointing to each row.", body='''
          var ix = K.sheet(svg, 150, 1030, 230, [{ t: "ADA" }, { t: "BEN" }, { t: "KIM" }, { t: "RAJ" }, { t: "ZOE" }], { lh: 50 });
          K.txt(ix, 265, 1005, "INDEX", "lab-fg mid sm");
          K.pop(tl, ix, C.sorted - 0.15);
          var t = el("g", {}, svg);
          ["RAJ", "ADA", "ZOE", "BEN", "KIM"].forEach(function (n, i) {
            el("rect", { x: 640, y: 1040 + i * 50, width: 300, height: 40, rx: 6, class: "card" }, t);
            K.txt(t, 660, 1070 + i * 50, n, "lab sm");
          });
          K.txt(t, 790, 1005, "TABLE", "lab mid sm");
          K.pop(tl, t, C.column - 0.15);
          var ps = el("g", {}, svg), map = [1, 3, 4, 0, 2];
          map.forEach(function (r, i) { K.arrow(ps, [395, 1075 + i * 50], [630, 1060 + r * 50], "ln"); });
          K.reveal(tl, ps, C.pointing - 0.1, 0.4);
''')
FR["04-btree"] = dict(note="Most databases store it as a B-tree, a wide, shallow tree.", body='''
          var tr = IX.tree(svg, 540, 1010);
          K.pop(tl, tr.root, C.btree - 0.15);
          K.pop(tl, tr.mid, C.wide - 0.15);
          K.pop(tl, tr.leaf, C.shallow - 0.15);
          K.reveal(tl, K.txt(svg, 540, 1400, "WIDE AND SHALLOW", "lab-fg mid"), C.tree - 0.1);
''')
FR["05-depth"] = dict(note="So even ten million rows are only a few levels deep.", body='''
          var tr = IX.tree(svg, 540, 1010);
          tr.g.setAttribute("opacity", "0.45");
          var path = el("path", { d: "M540 1032L840 1128M840 1172L932 1268", class: "k-strike" }, svg);
          G.draw(tl, path, K.at(C.few - 0.2), 0.5);
          K.reveal(tl, K.txt(svg, 540, 1380, "10 MILLION ROWS", "lab-fg mid"), C.million - 0.1);
          K.popIn(tl, G.pill(svg, 540, 1460, "A FEW HOPS, NOT A FULL SCAN", { align: "mid", size: 26, h: 50 }), C.deep - 0.1);
''')
FR["06-cost"] = dict(note="The cost: every write updates the index too, and it takes space.", body='''
          var w = K.card(svg, 540, 1040, 240, 70, "WRITE", { lit: true, size: 28 });
          K.pop(tl, w, C.write - 0.15);
          var a1 = K.arrow(svg, [470, 1080], [300, 1160]);
          var a2 = K.arrow(svg, [610, 1080], [780, 1160]);
          var t = K.card(svg, 270, 1220, 260, 90, "TABLE", { size: 28 });
          var ix = K.card(svg, 810, 1220, 260, 90, "INDEX", { lit: true, size: 28 });
          K.reveal(tl, t, C.write);
          K.drawArrow(tl, a1, C.write, 0.3);
          K.drawArrow(tl, a2, C.updates - 0.05, 0.3);
          K.pop(tl, ix, C.index - 0.15);
          var m = el("g", {}, svg);
          K.txt(m, 200, 1410, "DISK", "lab-fg");
          K.meter(m, 340, 1400, 540, 0.7);
          K.pop(tl, m, C.space - 0.2);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"user": "user", "million": "million", "every": "every", "index": "index"}, {}),
    ("f02-scan", "02-scan.html", {"database": "database", "scans": "scans", "table": "table", "row": "row"}, {}),
    ("f03-sorted", "03-sorted.html", {"index": "index", "sorted": "sorted", "column": "column",
                                      "pointing": "pointing", "row": "row"}, {}),
    ("f04-btree", "04-btree.html", {"store": "keep", "btree": "b-tree", "wide": "wide", "shallow": "shallow",
                                    "tree": "tree"}, {}),
    ("f05-depth", "05-depth.html", {"million": "million", "rows": "rows", "few": "few", "levels": "levels",
                                    "deep": "deep"}, {}),
    ("f06-cost", "06-cost.html", {"cost": "cost", "write": "write", "updates": "updates", "index": "index",
                                  "space": "space"}, {}),
    ("f07-recap", "07-recap.html", {"index": "index", "columns": "columns", "search": "search", "notcol": "not",
                                    "every": "every", "column": "column"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "this", "follow": "follow", "n73": "seventy-three"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"one", "user", "ten", "million", "every", "index"},
    {"scans", "whole", "table", "row"},
    {"index", "sorted", "copy", "column", "pointing"},
    {"b-tree", "wide", "shallow"},
    {"ten", "million", "few", "levels", "deep"},
    {"cost", "write", "index", "space"},
    {"index", "search", "not", "every", "column"},
    {"save", "follow", "part", "seventy-three"},
]

EPISODE = "72"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["SCAN", "SORT", "BTREE", "DEPTH", "COST"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["THE FULL TABLE SCAN", "A SORTED COPY", "THE B-TREE", "A FEW LEVELS DEEP", "THE PRICE"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("search", 1), ("column", 4)]  # spoken name -> stage (0-based)
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["INDEX WHAT YOU SEARCH BY", "NOT EVERY COLUMN"], ["index", "notcol"], "EVERY INDEX COSTS WRITES", "column")
write_close(EP, 73, "seventy-three")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep72 templates written")
