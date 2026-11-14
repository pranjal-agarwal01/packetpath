import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd59-autocomplete-trie"

# Standard trie (prefix tree). The words are an example set: cat, car, cake, can, dog.
SCENE = KIT + r'''// Episode 59's picture: a trie of circles with one letter each; the walked path lights up.
var TR = (function () {
  var el = G.el;
  // nodes: id -> [x, y, letter, parent id]
  var N = { r: [540, 1050, "", null], c: [380, 1140, "C", "r"], d: [700, 1140, "D", "r"], a: [380, 1230, "A", "c"],
    o: [700, 1230, "O", "d"], t: [230, 1330, "T", "a"], rr: [330, 1330, "R", "a"], k: [430, 1330, "K", "a"],
    n: [530, 1330, "N", "a"], g: [700, 1330, "G", "o"], e: [430, 1420, "E", "k"] };
  // draws the whole trie; returns {g, node: id -> group, edge: id -> path, hi: id -> lit ring}
  function trie(parent, s) {
    s = s || 1;
    var g = el("g", {}, parent), node = {}, edge = {}, hi = {}, eg = el("g", {}, g), ng = el("g", {}, g);
    Object.keys(N).forEach(function (id) {
      var p = N[id];
      if (p[3]) { var q = N[p[3]]; edge[id] = el("path", { d: "M" + q[0] + " " + (q[1] + 26) + "L" + p[0] + " " + (p[1] - 26), class: "ln" }, eg); }
      var n = el("g", {}, ng);
      el("circle", { cx: p[0], cy: p[1], r: id == "r" ? 14 : 26, class: id == "r" ? "fg" : "tr-node" }, n);
      if (p[2]) K.txt(n, p[0], p[1] + 10, p[2], "lab-fg mid");
      hi[id] = el("circle", { cx: p[0], cy: p[1], r: 33, class: "tr-hi", opacity: 0 }, n);
      node[id] = n;
    });
    return { g: g, node: node, edge: edge, hi: hi, N: N };
  }
  return { trie: trie };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): don't scan a million words per keystroke; a trie finds suggestions.", body='''
          var list = K.sheet(svg, 140, 1040, 300, [{ t: "apple", c: "k-code-d" }, { t: "cake", c: "k-code-d" },
            { t: "car", c: "k-code-d" }, { t: "cat", c: "k-code-d" }, { t: "...", c: "k-code-d" }], { lh: 54, dim: true });
          var x = K.cross(svg, 420, 1050, 22);
          K.txt(svg, 290, 1400, "SCAN EVERYTHING", "lab mid sm");
          var t = el("g", { transform: "translate(332 207) scale(0.82)" }, svg);
          TR.trie(t);
          var q = G.pill(svg, 700, 1460, "A TRIE INSTEAD", { align: "mid", size: 28, h: 50 });
          K.punch(tl, list, C.scan - 0.05, 1.04);
          K.punch(tl, q, C.trie - 0.05, 1.06);
''')
FR["02-prefix"] = dict(note="Autocomplete takes a prefix, like CA, and returns the most popular words that start with it.", body='''
          var box = K.card(svg, 540, 1080, 560, 86, null, { lit: true });
          K.txt(box, 300, 1092, "ca|", "k-code");
          K.txt(box, 760, 1092, "PREFIX", "lab mid sm");
          K.pop(tl, box, C.prefix - 0.15);
          var sug = K.sheet(svg, 260, 1150, 560, [{ t: "car", c: "k-code" }, { t: "cat", c: "k-code" }, { t: "cake", c: "k-code" }], { lh: 56 });
          K.pop(tl, sug, C.returns - 0.15);
          K.pop(tl, K.txt(svg, 540, 1440, "MOST POPULAR FIRST", "lab-fg mid"), C.popular - 0.1);
''')
FR["03-scan"] = dict(note="Checking every word in a huge list on every keystroke is far too slow.", body='''
          var rows = ["apple", "banana", "cake", "car", "cat", "dog", "..."].map(function (w) { return { t: w, c: "k-code-d" }; });
          var list = K.sheet(svg, 330, 1020, 420, rows, { lh: 50, dim: true });
          var bar = el("rect", { x: 342, y: 1046, width: 396, height: 44, rx: 6, class: "tr-hi" }, svg);
          tl.fromTo(bar, { y: 0 }, { y: 300, duration: 1.6, ease: "none", immediateRender: false }, K.at(C.checking));
          K.pop(tl, K.txt(svg, 540, 1470, "EVERY WORD, EVERY KEYSTROKE", "lab-fg mid"), C.keystroke - 0.15);
          K.popIn(tl, G.pill(svg, 860, 1250, "TOO SLOW", { align: "mid", size: 26, h: 48 }), C.slow - 0.1);
''')
FR["04-trie"] = dict(note="A trie stores words letter by letter. Each node is one letter, and words share their prefixes.", body='''
          var T = TR.trie(svg);
          ["c", "a", "t", "rr", "k", "e", "n", "d", "o", "g"].forEach(function (id, i) {
            K.reveal(tl, T.node[id], C.letter - 0.3 + i * 0.12, 0.25);
            if (T.edge[id]) K.reveal(tl, T.edge[id], C.letter - 0.3 + i * 0.12, 0.25);
          });
          K.pop(tl, K.txt(svg, 840, 1250, "ONE LETTER", "lab-fg mid sm"), C.node - 0.1);
          K.fade(tl, T.hi.c, C.share - 0.1, 0, 1, 0.3);
          K.fade(tl, T.hi.a, C.share, 0, 1, 0.3);
          K.pop(tl, G.pill(svg, 820, 1440, "SHARED PREFIX: CA", { align: "mid", size: 24, h: 44, outline: true }), C.prefixes - 0.15);
''')
FR["05-walk"] = dict(note="To complete CA, walk down C, then A. Every word below that node starts with CA.", body='''
          var T = TR.trie(svg);
          K.fade(tl, T.hi.c, C.c - 0.05, 0, 1, 0.25);
          K.fade(tl, T.hi.a, C.a - 0.05, 0, 1, 0.25);
          var sub = el("rect", { x: 180, y: 1290, width: 410, height: 170, rx: 16, class: "tr-sub" }, svg);
          K.reveal(tl, sub, C.below - 0.1);
          K.fade(tl, T.node.d, C.below, 1, 0.3, 0.3);
          K.fade(tl, T.node.o, C.below, 1, 0.3, 0.3);
          K.fade(tl, T.node.g, C.below, 1, 0.3, 0.3);
          K.pop(tl, K.txt(svg, 800, 1440, "ALL START WITH CA", "lab-fg mid"), C.starts - 0.15);
''')
FR["06-topk"] = dict(note="Store the top few suggestions at each node, so you never search the whole branch.", body='''
          var T = TR.trie(svg);
          T.hi.a.setAttribute("opacity", 1);
          var c = K.sheet(svg, 760, 1040, 210, [{ t: "AT NODE A", c: "lab-fg sm" }, { t: "1 car", c: "k-code" }, { t: "2 cat", c: "k-code" }, { t: "3 cake", c: "k-code" }], { lh: 50 });
          K.pop(tl, c, C.top - 0.15);
          K.pop(tl, K.txt(svg, 865, 1340, "TOP, STORED", "lab-fg mid sm"), C.suggestions - 0.1);
          K.pop(tl, G.pill(svg, 760, 1440, "NO BRANCH SEARCH", { align: "mid", size: 26, h: 46 }), C.never - 0.1);
''')

CSS = '''
.tr-node { fill: #0b0b0b; stroke: #f2f2f0; stroke-width: 2.6; }
.tr-hi { fill: none; stroke: #f2f2f0; stroke-width: 3.4; }
.tr-sub { fill: none; stroke: #f2f2f0; stroke-width: 3; stroke-dasharray: 10 8; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"scan": "scan", "million": "million", "words": "words", "keystroke": "keystroke",
                                  "trie": "trie", "finds": "finds", "suggestions": "suggestions"}, {}),
    ("f02-prefix", "02-prefix.html", {"autocomplete": "autocomplete", "prefix": "prefix", "ca": "ca",
                                      "returns": "returns", "popular": "popular", "words": "words",
                                      "start": "start"}, {}),
    ("f03-scan", "03-scan.html", {"checking": "checking", "every": "every", "word": "word", "huge": "huge",
                                  "list": "list", "keystroke": "keystroke", "far": "far", "slow": "slow"}, {}),
    ("f04-trie", "04-trie.html", {"trie": "trie", "stores": "stores", "words": "words", "letter": "letter",
                                  "node": "node", "share": "share", "prefixes": "prefixes"}, {}),
    ("f05-walk", "05-walk.html", {"complete": "complete", "ca": "ca", "walk": "walk", "c": "c", "a": "a",
                                  "every": "every", "below": "below", "starts": "starts"}, {}),
    ("f06-topk", "06-topk.html", {"store": "store", "top": "top", "suggestions": "suggestions", "node": "node",
                                  "never": "never", "branch": "branch"}, {}),
    ("f07-recap", "07-recap.html", {"prefix": "prefix", "walk": "walk", "outw": "out",
                                    "autocomplete": "autocomplete"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n60": "sixty"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"don't", "scan", "million", "keystroke", "trie", "suggestions"},
    {"prefix", "ca", "popular", "start"},
    {"every", "word", "keystroke", "slow"},
    {"trie", "letter", "node", "share", "prefixes"},
    {"ca", "walk", "c", "a", "below", "starts"},
    {"top", "few", "suggestions", "never", "branch"},
    {"prefix", "walk", "trie", "top", "out"},
    {"save", "follow", "part", "sixty"},
]

EPISODE = "59"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["PREFIX", "SCAN", "TRIE", "WALK", "TOP"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["THE PREFIX", "WHY NOT SCAN", "THE TRIE", "WALK THE PREFIX", "CACHE THE TOP"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("prefix", 0), ("walk", 3), ("suggestions", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["PREFIX IN", "WALK THE TRIE", "TOP SUGGESTIONS OUT"], ["prefix", "walk", "outw"],
            "AUTOCOMPLETE, PART ONE", "autocomplete")
write_close(EP, 60, "sixty")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS + CSS)
print("ep59 templates written")
