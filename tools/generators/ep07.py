import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

EP = "sd07-sharding-replication"

SCENE = r'''// Episode 07's pictures: database cylinders. Replication = the same rows on every cylinder; sharding = each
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
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): requests pour into one database that can't keep up. Two fixes.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          DB.seg(lines, [170, 1262], [730, 1262], "ln");
          el("text", { x: 170, y: 1330, class: "lab" }, top).textContent = "REQUESTS";
          var db = DB.cyl(top, 820, 1170, 160, 170, { label: "DATABASE", rows: 3 });
          var full = G.pill(svg, 820, 1090, "CAN'T KEEP UP", { align: "mid", size: 28 });
          // a dense stream already flowing at frame 1 (frame 1 is the cover)
          var K = 10, X0 = 180, X1 = 730, ps = [];
          for (var i = 0; i < K; i++) { var p = DB.packet(req); p.setAttribute("opacity", 1); ps.push(p); }
          var S = { p: 0 };
          function draw() {
            for (var i = 0; i < K; i++) {
              var f = ((i / K) + S.p) % 1, x = X0 + f * (X1 - X0);
              ps[i].setAttribute("transform", "translate(" + x.toFixed(1) + " 1252)");
            }
          }
          draw();
          tl.fromTo(S, { p: 0 }, { p: C.dur * 0.9, duration: C.dur, ease: "none", onUpdate: draw }, 0);
          DB.pulse(tl, full, C.cant, 1.12);
          var fixes = G.pill(svg, 540, 1462, "2 FIXES: COPY · SPLIT", { align: "mid", size: 28, outline: true });
          DB.pop(tl, fixes, C.fixes - 0.05);
''')
FR["02-replicate"] = dict(note="Replication: the same data copied onto several machines.", body='''
          var top = el("g", {}, svg);
          var L = el("g", {}, top), R = el("g", {}, top);
          DB.cyl(L, 260, 1150, 140, 150, { label: "COPY", rows: 3, dimLabel: true });
          DB.cyl(R, 820, 1150, 140, 150, { label: "COPY", rows: 3, dimLabel: true });
          var P = DB.cyl(top, 540, 1150, 140, 150, { label: "PRIMARY", rows: 3 });
          tl.fromTo(L, { opacity: 0, x: 280 }, { opacity: 1, x: 0, duration: 0.55, ease: "power3.out" }, C.copy - 0.1);
          tl.fromTo(R, { opacity: 0, x: -280 }, { opacity: 1, x: 0, duration: 0.55, ease: "power3.out" }, C.copy - 0.1);
          var same = G.pill(svg, 540, 1462, "SAME DATA · 3 MACHINES", { align: "mid", size: 28 });
          DB.pop(tl, same, C.machines - 0.15);
''')
FR["03-reads"] = dict(note="Reads spread across the copies; if one machine dies, another takes over.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var XS = [260, 540, 820], TOPY = 1210;
          XS.forEach(function (x) { DB.seg(lines, [540, 1086], [x, TOPY - 22], "ln-dim"); });
          DB.card(top, 540, 1050, 150, 72, "APP");
          XS.forEach(function (x, k) { DB.cyl(top, x, TOPY, 130, 130, { label: k ? "COPY" : "PRIMARY", rows: 3, dimLabel: k > 0 }); });
          var dead = DB.cyl(top, 820, TOPY, 130, 130, { rows: 3, cls: "dead-c" });
          dead.setAttribute("opacity", 0);
          // reads take turns
          [0, 1, 2].forEach(function (k) {
            DB.travel(tl, req, [540, 1090], [[[XS[k], TOPY - 10], 0.45]], C.spread - 0.15 + k * 0.32);
          });
          tl.fromTo(dead, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.dies - 0.05);
          var no = DB.cross(svg, 820, TOPY + 70);
          tl.fromTo(no, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.dies + 0.05);
          // the next read heads for the dead copy, then goes to the middle one
          DB.travel(tl, req, [540, 1090], [[[700, 1150], 0.3], [[540, TOPY - 10], 0.35]], C.another - 0.25);
          var fo = G.pill(svg, 540, 1462, "FAILOVER", { align: "mid", size: 28 });
          DB.pop(tl, fo, C.over - 0.1);
''')
FR["04-limit"] = dict(note="Every copy still holds everything, and writes still land on one primary.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var XS = [260, 540, 820], TOPY = 1210;
          DB.seg(lines, [260, 1086], [260, TOPY - 22], "ln-dim");
          DB.card(top, 260, 1050, 170, 72, "WRITES");
          var cs = XS.map(function (x, k) { return DB.cyl(top, x, TOPY, 130, 130, { label: k ? "COPY" : "PRIMARY", rows: 3, dimLabel: k > 0 }); });
          cs.forEach(function (c, k) { DB.lightRows(tl, c, C.everything - 0.1 + k * 0.12); });
          [0, 1, 2].forEach(function (k) {
            DB.travel(tl, req, [260, 1090], [[[260, TOPY - 10], 0.4]], C.writes - 0.1 + k * 0.3);
          });
          var one = G.pill(svg, 540, 1462, "WRITES: ONE PRIMARY", { align: "mid", size: 28 });
          DB.pop(tl, one, C.primary - 0.1);
''')
FR["05-shard"] = dict(note="Sharding splits the data: users A to M on one machine, N to Z on another.", body='''
          var top = el("g", {}, svg);
          var whole = DB.cyl(top, 540, 1140, 150, 150, { rows: 4 });
          var L = el("g", { opacity: 0 }, top), R = el("g", { opacity: 0 }, top);
          DB.cyl(L, 300, 1140, 140, 150, { label: "A–M", rows: 2 });
          DB.cyl(R, 780, 1140, 140, 150, { label: "N–Z", rows: 2 });
          tl.fromTo(whole, { opacity: 1 }, { opacity: 0, duration: 0.25, immediateRender: false }, C.split - 0.1);
          tl.fromTo(L, { opacity: 0, x: 240 }, { opacity: 1, x: 0, duration: 0.5, ease: "power3.out", immediateRender: false }, C.split - 0.1);
          tl.fromTo(R, { opacity: 0, x: -240 }, { opacity: 1, x: 0, duration: 0.5, ease: "power3.out", immediateRender: false }, C.split - 0.1);
          var a = G.pill(svg, 300, 1060, "ASHA", { align: "mid", size: 26 });
          var r = G.pill(svg, 780, 1060, "RAVI", { align: "mid", size: 26 });
          tl.fromTo(a, { opacity: 0, y: -20 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, C.m - 0.1);
          tl.fromTo(r, { opacity: 0, y: -20 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, C.z - 0.1);
          var key = G.pill(svg, 540, 1462, "SPLIT BY KEY", { align: "mid", size: 28 });
          DB.pop(tl, key, C.another - 0.15);
''')
FR["06-both"] = dict(note="Each shard holds less and takes its own writes; big systems copy each shard too.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var SX = [300, 780];
          var reps = el("g", { opacity: 0 }, top);
          SX.forEach(function (x, k) {
            DB.seg(reps, [x, 1286], [x - 80, 1312], "dash");
            DB.seg(reps, [x, 1286], [x + 80, 1312], "dash");
            DB.cyl(reps, x - 80, 1318, 80, 64, { rows: 1 });
            DB.cyl(reps, x + 80, 1318, 80, 64, { rows: 1 });
          });
          SX.forEach(function (x, k) { DB.cyl(top, x, 1110, 140, 150, { inner: k ? "N–Z" : "A–M" }); });
          [0, 1, 2, 3].forEach(function (k) {
            DB.travel(tl, req, [SX[k % 2], 1010], [[[SX[k % 2], 1100], 0.35]], C.writes - 0.1 + k * 0.22);
          });
          var spread = G.pill(svg, 540, 1462, "WRITES SPREAD OUT", { align: "mid", size: 28 });
          DB.pop(tl, spread, C.spread - 0.1);
          tl.fromTo(reps, { opacity: 0, y: -24 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out", immediateRender: false }, C.copy - 0.15);
          tl.fromTo(spread, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, C.copy - 0.2);
          var both = G.pill(svg, 540, 1462, "SPLIT, THEN COPY EACH PIECE", { align: "mid", size: 28 });
          DB.pop(tl, both, C.copy);
''')

CSS = '''
.drow { stroke: #5e5e5c; stroke-width: 6; stroke-linecap: round; fill: none; }
.drow-on { stroke: #f2f2f0; stroke-width: 6; stroke-linecap: round; fill: none; }
.dead-c .cyl, .dead-c .cyl-top { stroke: #6e6e6c; stroke-dasharray: 7 9; }
.dead-c .drow { stroke: #2a2a28; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"database": "database", "cant": "can't", "fixes": "fixes", "both": "both"}, {}),
    ("f02-replicate", "02-replicate.html", {"replication": "replication", "copy": "copy", "same": "same",
                                            "machines": "machines"}, {}),
    ("f03-reads", "03-reads.html", {"reads": "reads", "spread": "spread", "copies": "copies", "dies": "dies",
                                    "another": "another", "over": "over"}, {}),
    ("f04-limit", "04-limit.html", {"every": "every", "everything": "everything", "writes": "writes",
                                    "primary": "primary"}, {}),
    ("f05-shard", "05-shard.html", {"sharding": "sharding", "split": "split", "users": "users", "m": "m", "z": "z",
                                    "another": "another"}, {}),
    ("f06-both", "06-both.html", {"less": "less", "writes": "writes", "spread": "spread", "both": "both",
                                  "copy": "copy", "piece": "piece"}, {}),
    ("f07-recap", "07-recap.html", {"copy": "copy", "split": "split", "both": "both"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow", "eight": "eight"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"database", "can't", "fixes", "both"},
    {"replication", "copy", "same", "data"},
    {"reads", "spread", "copies", "dies", "another"},
    {"everything", "writes", "primary"},
    {"sharding", "split", "users"},
    {"less", "writes", "spread", "both", "copy"},
    {"copy", "reads", "safety", "split", "size", "writes", "both"},
    {"save", "follow", "part", "eight"},
]

EPISODE = "07"
STAGES = ["COPY", "READS", "LIMIT", "SHARD", "BOTH"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
# Step tag per frame (the recap and close share one).
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(STAGES)] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("copy", 0), ("split", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["COPY: READS + SAFETY", "SPLIT: SIZE + WRITES"], ["copy", "split"], "USUALLY, YOU NEED BOTH", "both")
write_close(EP, 8, "eight")
configure_build(EP, CONFIG)
add_css(EP, CSS)
print("ep07 templates written")
