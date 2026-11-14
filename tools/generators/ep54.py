import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd54-cloudflare-regex"

# Facts follow Cloudflare's "Details of the Cloudflare outage on July 2, 2019". The regex on screen is the critical
# part the postmortem quotes, .*(?:.*=.*); times are UTC.
SCENE = KIT + r'''// Episode 54's picture: the firewall rule as a small card, a world of servers as a row of small cubes, CPU meters,
// and a 502 page; the fix is a staged rollout (one server, then a few, then all).
var CF = (function () {
  var el = G.el;
  // a row of n small servers centred on cx at y
  function fleet(parent, cx, y, n, step, s) {
    var out = [], x0 = cx - (n - 1) * step / 2;
    for (var i = 0; i < n; i++) out.push(K.server(parent, x0 + i * step, y, s || 46, null));
    return out;
  }
  return { fleet: fleet };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): one bad regex broke Cloudflare for 27 minutes.", body='''
          var rule = K.sheet(svg, 190, 1020, 700, [{ t: "WAF RULE · REGEX", c: "lab-fg" }, { t: ".*(?:.*=.*)", c: "k-code" }], { lh: 56 });
          var e = el("g", {}, svg);
          K.browser(e, 540, 1300, 420, 190, null);
          K.txt(e, 540, 1330, "502", "k-big");
          K.txt(svg, 150, 1462, "JUL 2, 2019", "lab-fg");
          G.pill(svg, 930, 1453, "27 MINUTES DOWN", { align: "end", size: 24, h: 40 });
          K.punch(tl, rule, C.regex - 0.05, 1.04);
          K.punch(tl, e, C.broke - 0.05, 1.06);
''')
FR["02-change"] = dict(note="July 2nd, 2019. An engineer deployed a small firewall rule change to catch cross-site scripting.", body='''
          K.person(svg, 200, 1130, 0.9);
          var r = el("g", {}, svg);
          K.card(r, 600, 1130, 520, 130, null, { lit: true });
          K.txt(r, 600, 1115, "FIREWALL (WAF) RULE", "lab-fg mid");
          K.txt(r, 600, 1160, "A SMALL CHANGE", "lab mid sm");
          K.pop(tl, r, C.firewall - 0.25);
          var x = G.pill(svg, 600, 1330, "CATCH CROSS-SITE SCRIPTING (XSS)", { align: "mid", size: 24, h: 44, outline: true });
          K.pop(tl, x, C.scripting - 0.3);
          K.txt(svg, 150, 1462, "13:42 UTC", "lab-fg");
''')
FR["03-global"] = dict(note="Rule changes could go to every server worldwide in seconds. This one did.", body='''
          var r = K.card(svg, 540, 1030, 300, 70, "RULE", { lit: true, size: 26 });
          var row = CF.fleet(svg, 540, 1250, 7, 120, 46);
          var arrows = el("g", {}, svg);
          row.forEach(function (s, i) {
            var x = 540 - 3 * 120 + i * 120;
            K.seg(arrows, [540, 1070], [x, 1190], "ln");
          });
          K.reveal(tl, arrows, C.every - 0.2, 0.4);
          row.forEach(function (s, i) { K.light(tl, s, C.seconds - 0.2 + i * 0.04); });
          K.pop(tl, G.pill(svg, 540, 1430, "EVERYWHERE, IN SECONDS", { align: "mid", size: 26, h: 46 }), C.did - 0.2);
''')
FR["04-backtrack"] = dict(note="Its regex could backtrack: on some inputs, it tried more and more ways to match.", body='''
          var rule = K.sheet(svg, 190, 1000, 700, [{ t: ".*(?:.*=.*)", c: "k-code" }], { lh: 56 });
          K.txt(svg, 540, 1160, "BACKTRACKING (SIMPLIFIED)", "lab-fg mid");
          var tries = el("g", {}, svg);
          for (var i = 0; i < 6; i++) {
            var w = 60 + i * i * 22;
            var bar = el("path", { d: "M220 " + (1220 + i * 40) + "H" + (220 + Math.min(w, 660)), class: i < 5 ? "lt-bar" : "lt-bar-hot" }, tries);
            K.reveal(tl, bar, C.tried - 0.3 + i * 0.22, 0.15);
          }
          K.txt(svg, 900, 1478, "TRIES PER INPUT", "lab end sm");
          K.punch(tl, rule, C.backtrack - 0.05, 1.04);
''')
FR["05-cpu"] = dict(note="CPUs serving web traffic hit nearly a hundred percent everywhere, and visitors saw 502 errors.", body='''
          K.txt(svg, 540, 1040, "CPU, SERVING WEB TRAFFIC", "lab-fg mid");
          var ms = [0, 1, 2].map(function (k) { return K.meter(svg, 220, 1100 + k * 60, 640, 0.25); });
          ms.forEach(function (m, k) {
            tl.fromTo(m.fill, { attr: { d: "M220 " + (1100 + k * 60) + "H380" } }, { attr: { d: "M220 " + (1100 + k * 60) + "H850" }, duration: 0.8, ease: "power2.in", immediateRender: false }, K.at(C.hundred - 0.5 + k * 0.1));
          });
          K.reveal(tl, K.txt(svg, 860, 1300, "≈ 100%", "lab-fg end"), C.percent - 0.1);
          var e = el("g", {}, svg);
          K.browser(e, 540, 1400, 340, 130, null);
          K.txt(e, 540, 1430, "502", "k-num");
          K.pop(tl, e, C.r502 - 0.2);
''')
FR["06-fix"] = dict(note="They switched the firewall rules off globally. The fix: a regex engine with run-time guarantees, and staged rollouts.", body='''
          var sw = el("g", {}, svg);
          el("rect", { x: 160, y: 1010, width: 120, height: 60, rx: 30, class: "card-fg" }, sw);
          var knob = el("circle", { cx: 250, cy: 1040, r: 22, class: "fg" }, sw);
          K.txt(sw, 310, 1050, "WAF RULES: OFF", "lab-fg");
          tl.fromTo(knob, { attr: { cx: 250 } }, { attr: { cx: 190 }, duration: 0.3, ease: "power2.out", immediateRender: false }, K.at(C.switched));
          K.txt(svg, 930, 1050, "14:07 UTC", "lab end sm");
          var eng = G.pill(svg, 540, 1180, "REGEX ENGINE WITH RUN-TIME LIMITS", { align: "mid", size: 24, h: 44 });
          K.pop(tl, eng, C.engine - 0.2);
          var st = el("g", {}, svg);
          [[1, 260], [3, 540], [7, 820]].forEach(function (s, k) {
            var g = el("g", {}, st);
            CF.fleet(g, s[1], 1330, s[0], 32, 22);
            K.txt(g, s[1], 1420, ["1 SERVER", "A FEW", "THEN ALL"][k], "lab-fg mid sm");
            K.pop(tl, g, C.staged - 0.2 + k * 0.3);
          });
''')

CSS = '''
.lt-bar { stroke: #8c8c8a; stroke-width: 16; stroke-linecap: round; fill: none; }
.lt-bar-hot { stroke: #f2f2f0; stroke-width: 16; stroke-linecap: round; fill: none; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"bad": "bad", "regex": "regex", "broke": "broke", "cloudflare": "cloudflare",
                                  "minutes": "minutes", "everywhere": "everywhere"}, {}),
    ("f02-change", "02-change.html", {"july": "july", "engineer": "engineer", "firewall": "firewall",
                                      "rule": "rule", "scripting": "scripting"}, {}),
    ("f03-global", "03-global.html", {"rule": "rule", "every": "every", "server": "server",
                                      "seconds": "seconds", "did": "did"}, {}),
    ("f04-backtrack", "04-backtrack.html", {"regex": "regex", "backtrack": "backtrack", "inputs": "inputs",
                                            "tried": "tried", "match": "match"}, {}),
    ("f05-cpu", "05-cpu.html", {"cpus": "cpus", "hundred": "hundred", "percent": "percent", "r502": "502",
                                "errors": "errors"}, {}),
    ("f06-fix", "06-fix.html", {"switched": "switched", "globally": "globally", "fix": "fix", "engine": "engine",
                                "guarantees": "guarantees", "staged": "staged"}, {}),
    ("f07-recap", "07-recap.html", {"regex": "regex", "everywhere": "everywhere", "down": "down",
                                    "stages": "stages"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n55": "fifty-five"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"bad", "regex", "broke", "cloudflare", "twenty-seven", "minutes", "everywhere"},
    {"2019", "firewall", "rule", "change", "cross-site", "scripting"},
    {"every", "server", "worldwide", "seconds"},
    {"regex", "backtrack", "more", "ways"},
    {"cpus", "hundred", "percent", "everywhere", "502", "errors"},
    {"off", "globally", "engine", "guarantees", "staged", "rollouts"},
    {"regex", "everywhere", "twenty-seven", "down", "stages"},
    {"save", "follow", "part", "fifty-five"},
]

EPISODE = "54"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["RULE", "GLOBAL", "REGEX", "CPU", "FIX"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["A SMALL RULE CHANGE", "PUSHED EVERYWHERE", "THE REGEX", "CPU AT 100%", "THE FIX"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("regex", 2), ("everywhere", 1), ("down", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["ONE REGEX", "PUSHED EVERYWHERE", "27 MINUTES DOWN"], ["regex", "everywhere", "down"],
            "ROLL OUT IN STAGES", "stages")
write_close(EP, 55, "fifty-five")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS + CSS)
print("ep54 templates written")
