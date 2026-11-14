import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS, tighten_recap

EP = "sd66-autocomplete-part2"

# The standard interview design (top-k per trie node, periodic rebuild from logs, in-memory trie sharded by prefix,
# caching, client debounce), labelled SIMPLIFIED. The suggestions on screen are made-up examples.
SCENE = KIT + r'''// Episode 66's picture: a search box with a suggestion list, a small trie whose nodes carry their own top-5 card,
// a log-to-trie batch job, prefix shards, and a typing timeline that waits for a pause.
var AC = (function () {
  var el = G.el;
  // a search box with typed text at (cx, cy)
  function box(parent, cx, cy, w, text) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - w / 2, y: cy - 34, width: w, height: 68, rx: 34, class: "card-fg" }, g);
    el("circle", { cx: cx - w / 2 + 40, cy: cy - 4, r: 12, class: "ln-fg" }, g);
    el("path", { d: "M" + (cx - w / 2 + 49) + " " + (cy + 5) + "L" + (cx - w / 2 + 58) + " " + (cy + 14), class: "ln-fg" }, g);
    g.t = K.txt(g, cx - w / 2 + 76, cy + 11, text, "k-code");
    return g;
  }
  // a trie node: a circle with a letter
  function node(parent, x, y, ch, lit) {
    var g = el("g", {}, parent);
    el("circle", { cx: x, cy: y, r: 30, class: lit ? "card-fg" : "card" }, g);
    K.txt(g, x, y + 10, ch, lit ? "lab-fg mid" : "lab mid");
    return g;
  }
  return { box: box, node: node };
})();
'''

SIMP = '''K.txt(svg, 930, 1478, "SIMPLIFIED", "lab end sm");'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): don't search the trie per keystroke; store the top five answers.", body='''
          var b = AC.box(svg, 540, 1050, 640, "sys");
          var list = K.sheet(svg, 220, 1110, 640, [{ t: "system design", c: "k-code" }, { t: "system of equations", c: "k-code-d" },
            { t: "sysadmin", c: "k-code-d" }, { t: "syscall", c: "k-code-d" }, { t: "systole", c: "k-code-d" }], { lh: 44 });
          var top = G.pill(svg, 540, 1450, "TOP 5, STORED AHEAD", { align: "mid", size: 28, h: 50 });
          K.punch(tl, b, C.keystroke - 0.05, 1.04);
          K.punch(tl, top, C.five - 0.05, 1.06);
''')
FR["02-topk"] = dict(note="At every prefix node, keep its top five suggestions, so one lookup answers the box.", body='''
          var g = el("g", {}, svg);
          var r = AC.node(g, 250, 1060, "s", true);
          var y = AC.node(g, 250, 1190, "y", true);
          var s2 = AC.node(g, 250, 1320, "s", true);
          K.seg(g, [250, 1090], [250, 1160], "ln-fg");
          K.seg(g, [250, 1220], [250, 1290], "ln-fg");
          var card = K.sheet(svg, 380, 1220, 520, [{ t: "\\"sys\\" TOP 5", c: "lab-fg" }, { t: "system design", c: "k-code" }, { t: "sysadmin  …", c: "k-code-d" }], { lh: 48 });
          var link = K.arrow(svg, [290, 1320], [372, 1300]);
          K.pop(tl, card, C.top - 0.2);
          K.drawArrow(tl, link, C.top - 0.1, 0.25);
          K.popIn(tl, G.pill(svg, 640, 1120, "ONE LOOKUP", { align: "mid", size: 26, h: 46 }), C.lookup - 0.15);
          ''' + SIMP)
FR["03-rebuild"] = dict(note="Popularity comes from search logs. A batch job counts queries, say every hour, and rebuilds those lists.", body='''
          var logs = el("g", {}, svg);
          [0, 1, 2].forEach(function (k) { K.page(logs, 200 + k * 30, 1130 + k * 18, { w: 100, h: 130, lit: k === 2 }); });
          K.txt(logs, 230, 1270, "SEARCH LOGS", "lab-fg mid sm");
          K.pop(tl, logs, C.logs - 0.25);
          var job = K.card(svg, 540, 1150, 200, 100, "COUNT", { lit: true, size: 28 });
          var a1 = K.arrow(svg, [320, 1150], [430, 1150]);
          K.drawArrow(tl, a1, C.batch - 0.1, 0.3);
          K.pop(tl, job, C.counts - 0.25);
          var t = el("g", {}, svg);
          AC.node(t, 860, 1100, "s", true);
          AC.node(t, 800, 1210, "y", false);
          AC.node(t, 920, 1210, "e", false);
          K.seg(t, [845, 1126], [815, 1183], "ln");
          K.seg(t, [875, 1126], [905, 1183], "ln");
          var a2 = K.arrow(svg, [650, 1150], [760, 1150]);
          K.drawArrow(tl, a2, C.rebuilds - 0.15, 0.3);
          K.pop(tl, t, C.rebuilds - 0.05);
          K.popIn(tl, G.pill(svg, 540, 1380, "SAY, EVERY HOUR", { align: "mid", size: 26, h: 46, outline: true }), C.hour - 0.15);
''')
FR["04-shard"] = dict(note="Keep the trie in memory, split across servers by prefix, with copies to share the load.", body='''
          K.txt(svg, 540, 1040, "IN MEMORY, SPLIT BY PREFIX", "lab-fg mid");
          var ss = [["A–H", 260], ["I–P", 540], ["Q–Z", 820]].map(function (r, i) {
            var g = el("g", {}, svg);
            K.server(g, r[1], 1130, 80, r[0]);
            K.pop(tl, g, C.split - 0.2 + i * 0.15);
            return g;
          });
          var cp = el("g", {}, svg);
          [260, 540, 820].forEach(function (x) { K.server(cp, x + 40, 1330, 50, null); });
          K.txt(cp, 540, 1450, "+ COPIES FOR LOAD", "lab-fg mid sm");
          K.pop(tl, cp, C.copies - 0.2);
''')
FR["05-cache"] = dict(note="Cache hot prefixes, even in the browser. Short prefixes repeat all day.", body='''
          var br = K.browser(svg, 300, 1150, 300, 200, "BROWSER CACHE");
          var c = el("g", {}, svg);
          ["\\"s\\"", "\\"sy\\"", "\\"sys\\""].forEach(function (p, i) { G.pill(c, 300, 1120 + i * 50, p, { align: "mid", size: 24, h: 38, outline: true }); });
          K.pop(tl, c, C.hot - 0.2);
          K.reveal(tl, br, C.browser - 0.3);
          var srv = K.server(svg, 800, 1150, 90, "EDGE CACHE");
          K.pop(tl, srv, C.cache - 0.25);
          K.popIn(tl, G.pill(svg, 540, 1430, "SHORT PREFIXES REPEAT ALL DAY", { align: "mid", size: 24, h: 44 }), C.repeat - 0.15);
''')
FR["06-debounce"] = dict(note="And on the phone or browser, wait for a short pause in typing before asking, not every letter.", body='''
          var b = AC.box(svg, 540, 1040, 640, "system d");
          var axis = el("path", { d: "M170 1240H910", class: "ln" }, svg);
          var keys = el("g", {}, svg);
          [200, 250, 300, 350, 400, 450, 500, 550].forEach(function (x) { el("rect", { x: x - 14, y: 1200, width: 28, height: 28, rx: 5, class: "card-fg" }, keys); });
          K.txt(keys, 370, 1180, "KEYSTROKES", "lab mid sm");
          K.pop(tl, keys, C.typing - 0.3);
          var gap = el("g", {}, svg);
          el("path", { d: "M570 1214H730", class: "dash" }, gap);
          K.txt(gap, 650, 1190, "PAUSE", "lab-fg mid sm");
          K.pop(tl, gap, C.pause - 0.2);
          var req = el("g", {}, svg);
          K.arrow(req, [760, 1240], [760, 1340]);
          G.pill(req, 760, 1380, "1 REQUEST", { align: "mid", size: 26, h: 46 });
          K.pop(tl, req, C.asking - 0.2);
          var no = el("g", {}, svg);
          K.cross(no, 230, 1330, 18);
          K.txt(no, 260, 1340, "NOT ONE PER LETTER", "lab-fg");
          K.pop(tl, no, C.letter - 0.2);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"search": "search", "trie": "trie", "keystroke": "keystroke", "top": "top",
                                  "five": "five"}, {}),
    ("f02-topk", "02-topk.html", {"prefix": "prefix", "top": "top", "five": "five", "lookup": "lookup"}, {}),
    ("f03-rebuild", "03-rebuild.html", {"popularity": "popularity", "logs": "logs", "batch": "batch",
                                        "counts": "counts", "hour": "hour", "rebuilds": "rebuilds"}, {}),
    ("f04-shard", "04-shard.html", {"memory": "memory", "split": "split", "prefix": "prefix",
                                    "copies": "copies", "load": "load"}, {}),
    ("f05-cache", "05-cache.html", {"cache": "cache", "hot": "hot", "browser": "browser", "repeat": "repeat"}, {}),
    ("f06-debounce", "06-debounce.html", {"phone": "phone", "pause": "pause", "typing": "typing",
                                          "asking": "asking", "letter": "letter"}, {}),
    ("f07-recap", "07-recap.html", {"precompute": "precompute", "rebuild": "rebuild", "split": "split",
                                    "cache": "cache", "wait": "wait", "fresh": "fresh"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n67": "sixty-seven"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"search", "trie", "keystroke", "top", "five"},
    {"prefix", "top", "five", "one", "lookup"},
    {"logs", "batch", "counts", "hour", "rebuilds"},
    {"memory", "split", "prefix", "copies"},
    {"cache", "hot", "browser", "repeat"},
    {"pause", "typing", "letter"},
    {"precompute", "rebuild", "split", "cache", "wait", "fresh", "fast"},
    {"save", "follow", "part", "sixty-seven"},
]

EPISODE = "66"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["TOP 5", "REBUILD", "SHARD", "CACHE", "WAIT"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["TOP 5 AT EVERY NODE", "REBUILD FROM LOGS", "SPLIT BY PREFIX", "CACHE HOT PREFIXES", "WAIT FOR A PAUSE"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("precompute", 0), ("rebuild", 1), ("split", 2), ("cache", 3), ("wait", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["PRECOMPUTE TOP 5", "REBUILD FROM LOGS", "SPLIT BY PREFIX", "CACHE HOT PREFIXES", "WAIT FOR A PAUSE"],
            ["precompute", "rebuild", "split", "cache", "wait"], "FRESH AND FAST", "fresh")
tighten_recap(EPS, EP)
write_close(EP, 67, "sixty-seven")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep66 templates written")
