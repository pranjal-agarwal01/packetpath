import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd70-monolith-micro"

# Monolith vs microservices (Fowler, "Microservices" 2014 and "MonolithFirst" 2015); Netflix moved from a monolith to
# hundreds of services (Netflix, "Completing the Netflix Cloud Migration", 2016).
SCENE = KIT + r'''// Episode 70's pictures: the monolith as one lit card holding three feature rows; services as small cards with their own databases.
var MS = (function () {
  var el = G.el;
  var FEATS = ["USERS", "ORDERS", "SEARCH"];
  // one big app: a lit card with the three feature rows inside; returns {g, rows}
  function mono(parent, cx, cy, w, h, title) {
    var g = el("g", {}, parent), rows = [];
    el("rect", { x: cx - w / 2, y: cy - h / 2, width: w, height: h, rx: 16, class: "card-fg" }, g);
    if (title) K.txt(g, cx, cy - h / 2 + 44, title, "lab-fg mid sm");
    var top = cy - h / 2 + (title ? 70 : 30), rh = (h - (title ? 90 : 50)) / 3;
    FEATS.forEach(function (f, i) {
      rows.push(K.card(g, cx, top + rh * i + rh / 2, w - 60, rh - 14, f, { size: 24 }));
    });
    g.rows = rows;
    return g;
  }
  return { mono: mono, FEATS: FEATS };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): Netflix once ran as one big program; now it's hundreds of services. Which should you build?", body='''
          var a = el("g", {}, svg);
          el("rect", { x: 140, y: 980, width: 300, height: 260, rx: 16, class: "card-fg" }, a);
          K.txt(a, 290, 1122, "ONE APP", "lab-fg mid");
          K.txt(a, 290, 1300, "NETFLIX, THEN", "lab mid sm");
          var ar = K.arrow(svg, [470, 1110], [600, 1110], "ln");
          var b = el("g", {}, svg);
          for (var r = 0; r < 4; r++) for (var c = 0; c < 4; c++)
            el("rect", { x: 640 + c * 72, y: 984 + r * 66, width: 54, height: 50, rx: 8, class: (r + c) % 3 ? "card" : "card-fg" }, b);
          K.txt(b, 782, 1300, "NETFLIX, NOW", "lab mid sm");
          var p = G.pill(svg, 540, 1430, "WHICH SHOULD YOU BUILD?", { align: "mid", size: 30, h: 54 });
          K.punch(tl, a, C.one - 0.05, 1.05);
          K.punch(tl, b, C.hundreds - 0.05, 1.05);
          K.punch(tl, p, C.build - 0.05, 1.06);
''')
FR["02-mono"] = dict(note="A monolith is one codebase, one deploy. Simple to build and debug.", body='''
          var m = MS.mono(svg, 540, 1130, 480, 290, "ONE CODEBASE");
          K.pop(tl, m, C.monolith - 0.15);
          var d = el("g", {}, svg);
          K.arrow(d, [540, 1290], [540, 1340], "ln-fg");
          K.txt(d, 540, 1385, "ONE DEPLOY", "lab-fg mid");
          K.pop(tl, d, C.deploy - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1460, "SIMPLE TO DEBUG", { align: "mid", size: 28, h: 52 }), C.simple - 0.1);
''')
FR["03-limit"] = dict(note="But every change ships everything, and you scale it all together.", body='''
          var m = MS.mono(svg, 290, 1130, 340, 260);
          var hi = el("rect", { x: 136, y: 1096, width: 308, height: 68, rx: 14, class: "ln-fg", style: "fill:none" }, svg);
          K.reveal(tl, hi, C.change - 0.1, 0.2);
          K.reveal(tl, K.txt(svg, 290, 1310, "ONE UPDATE", "lab-fg mid sm"), C.change);
          K.pop(tl, G.pill(svg, 290, 1400, "SHIPS EVERYTHING", { align: "mid", size: 26, h: 48, outline: true }), C.everything - 0.12);
          var cp = el("g", {}, svg);
          [700, 810, 920].forEach(function (x) {
            el("rect", { x: x - 45, y: 1040, width: 90, height: 180, rx: 12, class: "card-fg" }, cp);
            [0, 1, 2].forEach(function (k) { el("rect", { x: x - 30, y: 1062 + k * 50, width: 60, height: 36, rx: 6, class: "card" }, cp); });
          });
          K.txt(cp, 810, 1310, "SCALE IT ALL", "lab-fg mid sm");
          K.pop(tl, cp, C.scale - 0.15);
''')
FR["04-micro"] = dict(note="Microservices split by feature. Each owns its data and deploys alone.", body='''
          var sv = el("g", {}, svg), dbs = el("g", {}, svg);
          MS.FEATS.forEach(function (f, i) {
            var x = 220 + i * 320;
            K.card(sv, x, 1040, 240, 90, f, { lit: true, size: 26 });
            K.seg(dbs, [x, 1085], [x, 1130], "ln");
            K.db(dbs, x, 1150, 60, 70);
          });
          K.pop(tl, sv, C.split - 0.15);
          K.pop(tl, dbs, C.data - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1420, "EACH DEPLOYS ALONE", { align: "mid", size: 28, h: 52 }), C.alone - 0.12);
''')
FR["05-cost"] = dict(note="The cost: network calls that fail, and far more to run.", body='''
          var sv = el("g", {}, svg);
          MS.FEATS.forEach(function (f, i) { K.card(sv, 200 + i * 340, 1080, 220, 90, f, { lit: true, size: 26 }); });
          var a1 = K.arrow(svg, [312, 1080], [428, 1080]);
          var a2 = K.arrow(svg, [652, 1080], [768, 1080]);
          K.drawArrow(tl, a1, C.network - 0.1, 0.3);
          K.drawArrow(tl, a2, C.calls - 0.05, 0.3);
          var x = K.cross(svg, 710, 1030, 22);
          K.popIn(tl, x, C.fail - 0.1);
          K.reveal(tl, K.txt(svg, 710, 1180, "CALLS FAIL", "lab-fg mid sm"), C.fail);
          K.pop(tl, G.pill(svg, 540, 1380, "FAR MORE TO RUN", { align: "mid", size: 30, h: 54, outline: true }), C.run - 0.15);
''')
FR["06-rule"] = dict(note="Start with one. Split a piece out when it truly needs to.", body='''
          var m = MS.mono(svg, 330, 1140, 380, 300, "START HERE");
          K.pop(tl, m, C.start - 0.15);
          var pc = K.card(svg, 330, 1235, 320, 56, "SEARCH", { lit: true, size: 24 });
          pc.t.setAttribute("data-layout-allow-overlap", "");
          K.fade(tl, m.rows[2], C.split - 0.1, 1, 0, 0.1);
          tl.fromTo(pc, { opacity: 0 }, { opacity: 1, duration: 0.1 }, K.at(C.split - 0.1));
          tl.fromTo(pc, { x: 0 }, { x: 480, duration: 0.7, ease: "power2.inOut", immediateRender: false }, K.at(C.piece - 0.1));
          K.reveal(tl, K.txt(svg, 810, 1300, "ITS OWN SERVICE", "lab mid sm"), C.outof + 0.4);
          K.popIn(tl, G.pill(svg, 540, 1440, "ONLY WHEN IT TRULY NEEDS TO", { align: "mid", size: 26, h: 50 }), C.truly - 0.1);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"netflix": "netflix", "one": "one", "hundreds": "hundreds", "services": "services",
                                  "build": "build"}, {}),
    ("f02-mono", "02-mono.html", {"monolith": "monolith", "codebase": "codebase", "deploy": "deploy",
                                  "simple": "simple", "debug": "debug"}, {}),
    ("f03-limit", "03-limit.html", {"change": "update", "everything": "everything", "scale": "scale",
                                    "together": "together"}, {}),
    ("f04-micro", "04-micro.html", {"microservices": "microservices", "split": "split", "feature": "feature",
                                    "owns": "owns", "data": "data", "alone": "alone"}, {}),
    ("f05-cost", "05-cost.html", {"cost": "cost", "network": "network", "calls": "calls", "fail": "fail",
                                  "run": "run"}, {}),
    ("f06-rule", "06-rule.html", {"start": "start", "split": "split", "piece": "piece", "outof": "out",
                                  "truly": "truly", "needs": "needs"}, {}),
    ("f07-recap", "07-recap.html", {"one": "one", "app": "app", "hurts": "hurts", "split": "split",
                                    "piece": "piece", "piece2": "piece"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "this", "follow": "follow", "n71": "seventy-one"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"netflix", "one", "hundreds", "services", "build"},
    {"monolith", "codebase", "deploy", "simple"},
    {"update", "everything", "scale", "together"},
    {"microservices", "feature", "data", "alone"},
    {"cost", "network", "fail", "run"},
    {"start", "split", "piece", "truly"},
    {"one", "app", "hurts", "split"},
    {"save", "follow", "part", "seventy-one"},
]

EPISODE = "70"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["MONO", "LIMIT", "MICRO", "COST", "RULE"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["THE MONOLITH", "WHERE IT HURTS", "MICROSERVICES", "THE PRICE", "WHEN TO SPLIT"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("app", 0), ("split", 2)]  # spoken name -> stage (0-based)
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["ONE APP UNTIL IT HURTS", "SPLIT PIECE BY PIECE"], ["one", "split"], "MONOLITH FIRST", "piece2")
write_close(EP, 71, "seventy-one")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep70 templates written")
