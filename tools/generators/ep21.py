import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

EP = "sd21-clarifying-questions"

SCENE = r'''// Episode 21's pictures: the five clarifying questions, one small picture each (who and how many, what it
// must do, reads or writes, speed and downtime, how fresh). The hook is the empty first box you don't draw yet.
var CQ = (function () {
  var el = G.el;

  // a person: head and shoulders, s scales it (1 = full size)
  function person(parent, x, y, s, cls) {
    var g = el("g", {}, parent);
    el("circle", { cx: x, cy: y - 16 * s, r: 14 * s, class: (cls || "cq-p") + "-h" }, g);
    el("path", { d: "M" + (x - 28 * s) + " " + (y + 26 * s) + "Q" + x + " " + (y - 6 * s) + " " + (x + 28 * s) + " " + (y + 26 * s),
      class: (cls || "cq-p") + "-b" }, g);
    return g;
  }
  function crowd(parent, cx, cy, cols, rows, gap) {
    var g = el("g", {}, parent);
    for (var r = 0; r < rows; r++) for (var c = 0; c < cols; c++)
      person(g, cx + (c - (cols - 1) / 2) * gap, cy + (r - (rows - 1) / 2) * gap, 0.42, "cq-s");
    return g;
  }
  function tile(parent, cx, cy, w, h, label, cls) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - w / 2, y: cy - h / 2, width: w, height: h, rx: 12, class: cls || "card-fg" }, g);
    el("text", { x: cx, y: cy + 10, class: "lab-fg mid" }, g).textContent = label;
    return g;
  }
  function check(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("circle", { r: 18, class: "chk-c" }, i);
    el("path", { d: "M-7 0.5L-2 6L7.5 -5.5", class: "chk-m" }, i);
    return i;
  }
  function cross(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("circle", { r: 18, class: "x-c" }, i);
    el("path", { d: "M-7 -7L7 7M7 -7L-7 7", class: "x-m" }, i);
    return i;
  }
  // a horizontal meter: track plus a fill rect that grows to frac of the width
  function meter(parent, x, y, w, frac) {
    var g = el("g", {}, parent);
    el("rect", { x: x, y: y - 14, width: w, height: 28, rx: 14, class: "cq-trk" }, g);
    g.fill = el("rect", { x: x, y: y - 14, width: 0, height: 28, rx: 14, class: "cq-fill" }, g);
    g.to = Math.max(28, w * frac);
    return g;
  }
  function grow(tl, m, t) {
    tl.fromTo(m.fill, { attr: { width: 0 } }, { attr: { width: m.to }, duration: 0.6, ease: "power2.out", immediateRender: false }, t);
  }
  function at(t) { return Math.max(0.05, t); }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, at(t));
  }
  function popIn(tl, node, t) {
    tl.fromTo(node, { opacity: 0, scale: 0.4, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, at(t));
  }
  function pulse(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, at(t));
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, at(t) + 0.15);
  }
  // swap one label for another in place (both drawn, one fades out as the other fades in)
  function swap(tl, a, b, t) {
    tl.fromTo(a, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, at(t));
    tl.fromTo(b, { opacity: 0 }, { opacity: 1, duration: 0.25 }, at(t) + 0.05);
  }
  return { person: person, crowd: crowd, tile: tile, check: check, cross: cross, meter: meter, grow: grow, at: at,
    pop: pop, popIn: popIn, pulse: pulse, swap: swap };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): the empty first box, five numbered questions, ask them first.", body='''
          var box = el("g", {}, svg);
          el("rect", { x: 380, y: 1010, width: 320, height: 170, rx: 16, class: "cq-slot" }, box);
          el("text", { x: 540, y: 1118, class: "cq-qm" }, box).textContent = "?";
          el("text", { x: 540, y: 1228, class: "cq-note mid" }, box).textContent = "YOUR FIRST BOX: NOT YET";
          var nums = el("g", {}, svg), dots = [];
          [1, 2, 3, 4, 5].forEach(function (n, i) {
            var g = el("g", {}, nums), x = 300 + i * 120;
            el("circle", { cx: x, cy: 1318, r: 32, class: "cq-n-c" }, g);
            el("text", { x: x, y: 1329, class: "cq-n-t" }, g).textContent = n;
            dots.push(g);
          });
          var ask = G.pill(svg, 540, 1430, "ASK THESE FIRST", { align: "mid", size: 30, h: 54 });
          CQ.pulse(tl, box, C.draw - 0.05, 1.05);
          dots.forEach(function (d, i) { CQ.pulse(tl, d, C.five - 0.05 + i * 0.08, 1.18); });
          CQ.pulse(tl, ask, C.questions - 0.05, 1.08);
''')
FR["02-users"] = dict(note="Who uses it, and how many? A hundred users and a hundred million need different designs.", body='''
          var few = el("g", {}, svg);
          [-70, 0, 70].forEach(function (dx) { CQ.person(few, 270 + dx, 1195, 1); });
          var who = el("text", { x: 270, y: 1300, class: "lab-fg mid", "data-layout-allow-overlap": "" }, few);
          who.textContent = "WHO? HOW MANY?";
          var hundred = el("text", { x: 270, y: 1300, class: "lab-fg mid", opacity: 0, "data-layout-allow-overlap": "" }, few);
          hundred.textContent = "100 USERS";
          CQ.pop(tl, few, C.who - 0.15);
          CQ.swap(tl, who, hundred, C.hundred - 0.1);
          var many = el("g", {}, svg);
          CQ.crowd(many, 780, 1175, 6, 4, 44);
          el("text", { x: 780, y: 1300, class: "lab-fg mid" }, many).textContent = "100 MILLION";
          CQ.pop(tl, many, C.million - 0.15);
          var diff = G.pill(svg, 540, 1440, "DIFFERENT DESIGNS", { align: "mid", size: 30, h: 54 });
          CQ.pop(tl, diff, C.different - 0.1);
''')
FR["03-scope"] = dict(note="What must it do? Agree on three core features, and what's out of scope.", body='''
          var ex = el("text", { x: 540, y: 1032, class: "cq-note mid" }, svg);
          ex.textContent = "A PHOTO APP, FOR EXAMPLE";
          CQ.pop(tl, ex, C.what - 0.1);
          var cues = [C.three, C.core, C.features];
          ["UPLOAD", "FOLLOW", "FEED"].forEach(function (name, i) {
            var g = el("g", {}, svg), x = 250 + i * 290;
            CQ.tile(g, x, 1150, 230, 96, name);
            CQ.check(g, x + 104, 1104);
            CQ.pop(tl, g, cues[i] - 0.12);
          });
          var out = el("g", {}, svg);
          CQ.tile(out, 540, 1320, 300, 90, "MESSAGES", "cq-dash");
          CQ.cross(out, 682, 1277);
          G.pill(out, 540, 1430, "OUT OF SCOPE", { align: "mid", size: 28, outline: true });
          CQ.pop(tl, out, C.outof - 0.12);
''')
FR["04-reads"] = dict(note="More reads or more writes? Mostly reads: lean on caches and replicas.", body='''
          var r = el("g", {}, svg), w = el("g", {}, svg);
          el("text", { x: 130, y: 1130, class: "lab-fg" }, r).textContent = "READS";
          var mr = CQ.meter(r, 330, 1120, 600, 0.9);
          el("text", { x: 130, y: 1230, class: "lab-fg" }, w).textContent = "WRITES";
          var mw = CQ.meter(w, 330, 1220, 600, 0.1);
          el("text", { x: 930, y: 1290, class: "cq-note end" }, w).textContent = "(EXAMPLE)";
          CQ.pop(tl, r, C.reads - 0.15);
          CQ.grow(tl, mr, CQ.at(C.reads));
          CQ.pop(tl, w, C.writes - 0.15);
          CQ.grow(tl, mw, CQ.at(C.writes));
          CQ.pulse(tl, mr.fill, C.mostly - 0.05, 1.04);
          var lean = el("g", {}, svg);
          var p1 = G.pill(lean, 400, 1410, "CACHES", { align: "mid", size: 30, h: 54 });
          var p2 = G.pill(lean, 660, 1410, "REPLICAS", { align: "mid", size: 30, h: 54 });
          CQ.pop(tl, p1, C.caches - 0.12);
          CQ.pop(tl, p2, C.replicas - 0.12);
''')
FR["05-speed"] = dict(note="How fast must it answer, and how much downtime is okay?", body='''
          var fast = el("g", {}, svg);
          el("rect", { x: 120, y: 1060, width: 390, height: 360, rx: 16, class: "card-fg" }, fast);
          el("circle", { cx: 315, cy: 1190, r: 66, class: "cq-ring" }, fast);
          el("rect", { x: 303, y: 1106, width: 24, height: 14, rx: 3, class: "cq-solid" }, fast);
          el("path", { d: "M315 1190L355 1150", class: "ln-fg" }, fast);
          el("circle", { cx: 315, cy: 1190, r: 6, class: "cq-solid" }, fast);
          el("text", { x: 315, y: 1325, class: "lab-fg mid" }, fast).textContent = "HOW FAST?";
          el("text", { x: 315, y: 1372, class: "cq-note mid" }, fast).textContent = "LATENCY";
          CQ.pop(tl, fast, C.fast - 0.15);
          var up = el("g", {}, svg), gap;
          el("rect", { x: 570, y: 1060, width: 390, height: 360, rx: 16, class: "card-fg" }, up);
          for (var k = 0; k < 10; k++) {
            var b = el("rect", { x: 612 + k * 31, y: 1150, width: 22, height: 80, rx: 4, class: k === 6 ? "cq-down" : "cq-solid" }, up);
            if (k === 6) gap = b;
          }
          el("text", { x: 765, y: 1325, class: "lab-fg mid" }, up).textContent = "DOWNTIME?";
          el("text", { x: 765, y: 1372, class: "cq-note mid" }, up).textContent = "AVAILABILITY";
          CQ.pop(tl, up, C.downtime - 0.15);
          CQ.pulse(tl, gap, C.okay - 0.05, 1.25);
''')
FR["06-fresh"] = dict(note="Can data be a little stale? Likes on a post can lag; a bank balance can't.", body='''
          var stale = G.pill(svg, 540, 1040, "A LITTLE STALE?", { align: "mid", size: 30, h: 54 });
          CQ.pop(tl, stale, C.stale - 0.12);
          var likes = el("g", {}, svg);
          el("rect", { x: 120, y: 1110, width: 390, height: 310, rx: 16, class: "card-fg" }, likes);
          el("path", { d: "M315 1222C290 1204 276 1190 284 1172C291 1157 309 1158 315 1172C321 1158 339 1157 346 1172C354 1190 340 1204 315 1222Z", class: "cq-solid" }, likes);
          el("text", { x: 315, y: 1285, class: "lab-fg mid" }, likes).textContent = "LIKES ON A POST";
          var ok = el("g", {}, likes);
          CQ.check(ok, 230, 1365);
          el("text", { x: 262, y: 1375, class: "lab-fg" }, ok).textContent = "CAN LAG";
          CQ.pop(tl, likes, C.likes - 0.12);
          CQ.pop(tl, ok, C.lag - 0.1);
          var bank = el("g", {}, svg);
          el("rect", { x: 570, y: 1110, width: 390, height: 310, rx: 16, class: "card-fg" }, bank);
          el("path", { d: "M747 1190V1172A18 18 0 0 1 783 1172V1190", class: "ln-fg" }, bank);
          el("rect", { x: 735, y: 1188, width: 60, height: 44, rx: 6, class: "cq-solid" }, bank);
          el("text", { x: 765, y: 1285, class: "lab-fg mid" }, bank).textContent = "BANK BALANCE";
          var no = el("g", {}, bank);
          CQ.cross(no, 666, 1365);
          el("text", { x: 698, y: 1375, class: "lab-fg" }, no).textContent = "CAN'T LAG";
          CQ.pop(tl, bank, C.bank - 0.12);
          CQ.pop(tl, no, C.cant - 0.1);
''')

CSS = '''
.cq-slot { fill: none; stroke: #8c8c8a; stroke-width: 2.6; stroke-dasharray: 10 10; }
.cq-dash { fill: #050505; stroke: #8c8c8a; stroke-width: 2.4; stroke-dasharray: 9 8; }
.cq-qm { font: 600 76px "Geist Mono", monospace; fill: #8c8c8a; text-anchor: middle; }
.cq-note { font: 500 22px "Geist Mono", monospace; fill: #8c8c8a; letter-spacing: 0.08em; }
.cq-n-c { fill: #050505; stroke: #f2f2f0; stroke-width: 2.6; }
.cq-n-t { font: 600 30px "Geist Mono", monospace; fill: #f2f2f0; text-anchor: middle; }
.cq-p-h { fill: none; stroke: #f2f2f0; stroke-width: 3; }
.cq-p-b { fill: none; stroke: #f2f2f0; stroke-width: 3; stroke-linecap: round; }
.cq-s-h { fill: none; stroke: #c9c9c7; stroke-width: 2; }
.cq-s-b { fill: none; stroke: #c9c9c7; stroke-width: 2; stroke-linecap: round; }
.cq-trk { fill: #0b0b0b; stroke: #3c3c3a; stroke-width: 2; }
.cq-fill { fill: #f2f2f0; }
.cq-ring { fill: none; stroke: #f2f2f0; stroke-width: 3; }
.cq-solid { fill: #f2f2f0; }
.cq-down { fill: none; stroke: #8c8c8a; stroke-width: 2; stroke-dasharray: 4 4; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"draw": "draw", "box": "box", "five": "five", "questions": "questions"}, {}),
    ("f02-users", "02-users.html", {"who": "who", "many": "many", "hundred": "hundred", "users": "users",
                                    "million": "million", "different": "different"}, {}),
    ("f03-scope", "03-scope.html", {"what": "what", "three": "three", "core": "core", "features": "features",
                                    "outof": "out", "scope": "scope"}, {}),
    ("f04-reads", "04-reads.html", {"reads": "reads", "writes": "writes", "mostly": "mostly", "caches": "caches",
                                    "replicas": "replicas"}, {}),
    ("f05-speed", "05-speed.html", {"fast": "fast", "answer": "answer", "downtime": "downtime", "okay": "okay"}, {}),
    ("f06-fresh", "06-fresh.html", {"stale": "stale", "likes": "likes", "lag": "lag", "bank": "bank",
                                    "cant": "can't"}, {}),
    ("f07-recap", "07-recap.html", {"users": "users", "scope": "scope", "reads": "reads", "speed": "speed",
                                    "freshness": "freshness", "draw": "draw"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n22": "twenty-two"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"draw", "box", "five", "questions"},
    {"who", "many", "hundred", "million", "different"},
    {"what", "three", "core", "features", "scope"},
    {"reads", "writes", "mostly", "caches", "replicas"},
    {"fast", "answer", "downtime"},
    {"stale", "likes", "lag", "bank", "can't"},
    {"users", "scope", "reads", "writes", "speed", "freshness", "draw", "box"},
    {"save", "follow", "part", "twenty-two"},
]

EPISODE = "21"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["USERS", "SCOPE", "R/W", "SPEED", "FRESH"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in
                           enumerate(["WHO AND HOW MANY", "WHAT IT MUST DO", "READS OR WRITES",
                                      "SPEED AND DOWNTIME", "HOW FRESH"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("users", 0), ("scope", 1), ("reads", 2), ("speed", 3), ("freshness", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["USERS", "SCOPE", "READS VS WRITES", "SPEED", "FRESHNESS"],
            ["users", "scope", "reads", "speed", "freshness"], "NOW DRAW THE FIRST BOX", "draw")
# five rows: tighten the spacing so the last row clears the summary pill (as in Episode 14)
recap = EPS / EP / "src" / "frames" / "07-recap.tpl"
s = recap.read_text(encoding="utf-8")
for a, b in [("var y = 1060 + i * 90", "var y = 1045 + i * 82"), ('" 1000V1430', '" 985V1383')]:
    assert a in s, a
    s = s.replace(a, b)
recap.write_text(s, encoding="utf-8")
write_close(EP, 22, "twenty-two")
configure_build(EP, CONFIG)
add_css(EP, CSS)
print("ep21 templates written")
