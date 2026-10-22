import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

EP = "sd14-interview-plan"

SCENE = r'''// Episode 14's picture: one 45-minute bar, split into the five parts of the interview. Each step fills
// its own slice of the bar and shows one small picture of what to do in it.
var IP = (function () {
  var el = G.el;
  var X0 = 160, X1 = 920, H = 26;
  var SEG = [[0, 5], [5, 10], [10, 20], [20, 40], [40, 45]];
  function mx(m) { return X0 + (X1 - X0) * m / 45; }

  // the bar at height y: track, ticks and minute labels; slices before `cur` filled grey.
  // Returns the group, plus `on` (the current slice's fill, width 0 until it fills) when cur >= 0.
  function bar(parent, y, cur, o) {
    o = o || {};
    var g = el("g", {}, parent);
    if (!o.bare) {
      el("text", { x: X0, y: y - 24, class: "lab" }, g).textContent = "ONE PLAN THAT WORKS";
      el("text", { x: X1, y: y - 24, class: "lab end" }, g).textContent = "45 MIN";
    }
    el("rect", { x: X0, y: y, width: X1 - X0, height: H, rx: 6, class: "trk" }, g);
    SEG.forEach(function (s, i) {
      if (i < cur) el("rect", { x: mx(s[0]) + 3, y: y + 3, width: mx(s[1]) - mx(s[0]) - 6, height: H - 6, rx: 3, class: "seg-past" }, g);
    });
    [0, 5, 10, 20, 40, 45].forEach(function (m) {
      el("path", { d: "M" + mx(m).toFixed(1) + " " + (y - 6) + "V" + (y + H + 6), class: "tk" }, g);
      el("text", { x: mx(m).toFixed(1), y: y + H + 40, class: "tk-t mid" }, g).textContent = m;
    });
    if (cur >= 0) {
      var s = SEG[cur];
      g.on = el("rect", { x: mx(s[0]) + 3, y: y + 3, width: 0, height: H - 6, rx: 3, class: "seg-on" }, g);
      g.w = mx(s[1]) - mx(s[0]) - 6;
    }
    return g;
  }
  function fill(tl, b, t) {
    tl.fromTo(b.on, { attr: { width: 0 } }, { attr: { width: b.w }, duration: 0.6, ease: "power2.inOut", immediateRender: false }, t);
  }
  // a dashed outline around one slice (the hook's "first five")
  function outline(parent, y, k) {
    var s = SEG[k];
    return el("rect", { x: mx(s[0]) - 4, y: y - 8, width: mx(s[1]) - mx(s[0]) + 8, height: H + 16, rx: 8, class: "seg-hl" }, parent);
  }
  // a labelled box for the high-level design
  function card(parent, cx, cy, w, label) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - w / 2, y: cy - 37, width: w, height: 74, rx: 10, class: "card-fg" }, g);
    el("text", { x: cx, y: cy + 10, class: "bx-t" }, g).textContent = label;
    g.box = [cx - w / 2, cy - 37, w, 74];
    return g;
  }
  function arrow(parent, a, b) {
    var g = el("g", {}, parent);
    g.line = el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: "ln-fg" }, g);
    g.head = G.arrowHead(g, b[0], b[1], Math.atan2(b[1] - a[1], b[0] - a[0]));
    return g;
  }
  // the four boxes of a first design: client -> server -> database / cache
  var BOX = { client: [230, 1290, 170, "CLIENT"], server: [490, 1290, 170, "SERVER"],
    db: [800, 1235, 210, "DATABASE"], cache: [800, 1365, 170, "CACHE"] };
  function design(parent) {
    var g = el("g", {}, parent), lines = el("g", {}, g), b = {};
    Object.keys(BOX).forEach(function (k) { var v = BOX[k]; b[k] = card(g, v[0], v[1], v[2], v[3]); });
    b.a1 = arrow(lines, [318, 1290], [400, 1290]);
    b.a2 = arrow(lines, [578, 1272], [690, 1245]);
    b.a3 = arrow(lines, [578, 1308], [710, 1355]);
    g.b = b;
    return g;
  }
  function focus(parent, k) {
    var v = BOX[k];
    return el("rect", { x: v[0] - v[2] / 2 - 14, y: v[1] - 51, width: v[2] + 28, height: 102, rx: 16, class: "focus" }, parent);
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, t);
  }
  function pulse(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  return { bar: bar, fill: fill, outline: outline, card: card, arrow: arrow, design: design, focus: focus,
    pop: pop, pulse: pulse, BOX: BOX };
})();
'''

BAR_Y = 1080  # the bar's height in every step panel

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): a 45-minute clock and the bar, with the first five minutes outlined.", body='''
          var top = el("g", {}, svg);
          var clock = el("text", { x: 540, y: 1205, class: "clock" }, top);
          clock.textContent = "45:00";
          var b = IP.bar(top, 1275, -1, { bare: true });
          var hl = IP.outline(top, 1275, 0);
          var warn = G.pill(svg, 540, 1440, "DON'T WASTE THE FIRST 5", { align: "mid", size: 30, h: 54 });
          IP.pulse(tl, clock, C.fortyfive - 0.05, 1.06);
          tl.fromTo(hl, { opacity: 0.55 }, { opacity: 1, duration: 0.25, immediateRender: false }, C.waste - 0.1);
          IP.pulse(tl, warn, C.waste - 0.05);
''')
FR["02-clarify"] = dict(note="Minutes 0-5: clarify. Who uses it, what must it do, how big does it get?", body='''
          var b = IP.bar(svg, %(y)d, 0);
          IP.fill(tl, b, C.minutes - 0.1);
          var q = [G.bubble(svg, 400, 1250, "WHO USES IT?", { align: "mid", size: 30, tail: "mid" }),
                   G.bubble(svg, 680, 1335, "WHAT MUST IT DO?", { align: "mid", size: 30, tail: "mid" }),
                   G.bubble(svg, 400, 1420, "HOW BIG?", { align: "mid", size: 30, tail: "mid" })];
          IP.pop(tl, q[0], C.who - 0.1);
          IP.pop(tl, q[1], C.what - 0.1);
          IP.pop(tl, q[2], C.big - 0.15);
''' % {"y": BAR_Y})
FR["03-estimate"] = dict(note="Minutes 5-10: a quick estimate. Requests per second and storage, round numbers.", body='''
          var b = IP.bar(svg, %(y)d, 1);
          IP.fill(tl, b, C.estimate - 0.15);
          function est(x, title, icon) {
            var g = el("g", {}, svg);
            el("rect", { x: x, y: 1205, width: 340, height: 170, rx: 12, class: "card-fg" }, g);
            el("text", { x: x + 170, y: 1340, class: "bx-t" }, g).textContent = title;
            icon(g, x + 170, 1265);
            return g;
          }
          var req = est(170, "REQUESTS / SEC", function (g, cx, cy) {
            [-34, 0, 34].forEach(function (dy, i) {
              el("path", { d: "M" + (cx - 60 + i * 8) + " " + (cy + dy * 0.7) + "H" + (cx + 44 - i * 8), class: "ln-fg" }, g);
              G.arrowHead(g, cx + 52 - i * 8, cy + dy * 0.7, 0);
            });
          });
          var sto = est(570, "STORAGE", function (g, cx, cy) {
            el("path", { d: "M" + (cx - 46) + " " + (cy - 26) + "V" + (cy + 26) + "A46 14 0 0 0 " + (cx + 46) + " " + (cy + 26) + "V" + (cy - 26), class: "cyl" }, g);
            el("ellipse", { cx: cx, cy: cy - 26, rx: 46, ry: 14, class: "cyl-top" }, g);
            el("path", { d: "M" + (cx - 46) + " " + (cy) + "A46 14 0 0 0 " + (cx + 46) + " " + cy, class: "cyl-band" }, g);
          });
          IP.pop(tl, req, C.requests - 0.1);
          IP.pop(tl, sto, C.storage - 0.1);
          var rough = G.pill(svg, 540, 1450, "ROUND NUMBERS ARE FINE", { align: "mid", size: 28, outline: true });
          IP.pop(tl, rough, C.round - 0.1);
''' % {"y": BAR_Y})
FR["04-design"] = dict(note="Minutes 10-20: the big picture as boxes and arrows.", body='''
          var b = IP.bar(svg, %(y)d, 2);
          IP.fill(tl, b, C.ten - 0.15);
          var d = IP.design(svg), B = d.b;
          [[B.client, C.clients], [B.server, C.servers], [B.db, C.database], [B.cache, C.cache]].forEach(function (p) {
            IP.pop(tl, p[0], p[1] - 0.12);
          });
          [B.a1, B.a2, B.a3].forEach(function (a, i) {
            tl.fromTo(a.head, { opacity: 0 }, { opacity: 1, duration: 0.1 }, C.boxes + 0.25 + i * 0.15);
            G.draw(tl, a.line, C.boxes - 0.05 + i * 0.15, 0.35);
          });
''' % {"y": BAR_Y})
FR["05-deep"] = dict(note="Minutes 20-40: go deep on the one or two parts the interviewer cares about.", body='''
          var b = IP.bar(svg, %(y)d, 3);
          IP.fill(tl, b, C.deep - 0.15);
          var d = IP.design(svg), B = d.b;
          [B.client, B.db, B.a1, B.a2, B.a3, B.server, B.cache].forEach(function (n) { n.setAttribute("opacity", 0.3); });
          var f1 = IP.focus(svg, "server"), f2 = IP.focus(svg, "cache");
          [[f1, B.server, C.one], [f2, B.cache, C.two]].forEach(function (p) {
            tl.fromTo(p[0], { opacity: 0 }, { opacity: 1, duration: 0.3, ease: "power2.out" }, p[2] - 0.1);
            tl.fromTo(p[1], { opacity: 0.3 }, { opacity: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, p[2] - 0.1);
          });
          var most = G.pill(svg, 540, 1462, "MOST OF YOUR TIME", { align: "mid", size: 28 });
          IP.pop(tl, most, C.most - 0.1);
''' % {"y": BAR_Y})
FR["06-wrap"] = dict(note="Minutes 40-45: bottlenecks, trade-offs and what you'd build next.", body='''
          var b = IP.bar(svg, %(y)d, 4);
          IP.fill(tl, b, C.last - 0.15);
          var items = [["BOTTLENECKS", C.bottlenecks], ["TRADE-OFFS", C.tradeoffs], ["WHAT YOU'D BUILD NEXT", C.next]];
          items.forEach(function (it, i) {
            var p = G.pill(svg, 540, 1255 + i * 90, it[0], { align: "mid", size: 32, h: 58, outline: i > 0 });
            IP.pop(tl, p, it[1] - 0.1);
          });
''' % {"y": BAR_Y})

CSS = '''
.trk { fill: #0b0b0b; stroke: #3c3c3a; stroke-width: 2; }
.seg-past { fill: #5e5e5c; }
.seg-on { fill: #f2f2f0; }
.seg-hl { fill: none; stroke: #f2f2f0; stroke-width: 3; stroke-dasharray: 7 7; }
.tk { stroke: #5e5e5c; stroke-width: 2; }
.tk-t { font: 500 24px "Geist Mono", monospace; fill: #8c8c8a; }
.clock { font: 600 150px "Geist Mono", monospace; fill: #f2f2f0; text-anchor: middle; letter-spacing: 0.02em; }
.bx-t { font: 500 26px "Geist Mono", monospace; fill: #f2f2f0; letter-spacing: 0.08em; text-anchor: middle; }
.focus { fill: none; stroke: #f2f2f0; stroke-width: 3; stroke-dasharray: 8 8; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"fortyfive": "forty-five", "waste": "waste", "first": "first", "five": "five"}, {}),
    ("f02-clarify", "02-clarify.html", {"minutes": "minutes", "clarify": "clarify", "who": "who", "what": "what",
                                        "big": "big"}, {}),
    ("f03-estimate", "03-estimate.html", {"estimate": "estimate", "requests": "requests", "storage": "storage",
                                          "round": "round"}, {}),
    ("f04-design", "04-design.html", {"ten": "ten", "clients": "clients", "servers": "servers", "database": "database",
                                      "cache": "cache", "boxes": "boxes", "arrows": "arrows"}, {}),
    ("f05-deep", "05-deep.html", {"deep": "deep", "one": "one", "two": "two", "most": "most"}, {}),
    ("f06-wrap", "06-wrap.html", {"last": "last", "bottlenecks": "bottlenecks", "tradeoffs": "trade-offs",
                                  "next": "next"}, {}),
    ("f07-recap", "07-recap.html", {"clarify": "clarify", "estimate": "estimate", "design": "design", "deep": "deep",
                                    "wrap": "wrap", "wasted": "wasted"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow", "fifteen": "fifteen"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"forty-five", "minutes", "waste", "first", "five"},
    {"clarify", "who", "what", "big"},
    {"estimate", "requests", "second", "storage", "round"},
    {"ten", "big", "picture", "boxes", "arrows"},
    {"deep", "one", "two", "interviewer", "most"},
    {"last", "five", "bottlenecks", "trade-offs", "next"},
    {"clarify", "estimate", "design", "deep", "dive", "wrap", "wasted"},
    {"save", "follow", "part", "fifteen"},
]

EPISODE = "14"
# Strip labels must stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["CLARIFY", "SIZE", "DESIGN", "DIVE", "WRAP"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in
                           enumerate(["CLARIFY", "ESTIMATE", "DESIGN", "DEEP DIVE", "WRAP UP"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("clarify", 0), ("estimate", 1), ("design", 2), ("deep", 3), ("wrap", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["CLARIFY", "ESTIMATE", "DESIGN", "DEEP DIVE", "WRAP UP"],
            ["clarify", "estimate", "design", "deep", "wrap"], "45 MINUTES, NONE WASTED", "wasted")
# five rows: tighten the spacing so the last row clears the summary pill
recap = EPS / EP / "src" / "frames" / "07-recap.tpl"
s = recap.read_text(encoding="utf-8")
for a, b in [("var y = 1060 + i * 90", "var y = 1045 + i * 82"), ('" 1000V1430', '" 985V1383')]:
    assert a in s, a
    s = s.replace(a, b)
recap.write_text(s, encoding="utf-8")
write_close(EP, 15, "fifteen")
configure_build(EP, CONFIG)
add_css(EP, CSS)
print("ep14 templates written")
