import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd76-newsfeed-part2"

# A generic news feed design, labelled SIMPLIFIED: fan-out on write (push into each follower's precomputed feed),
# fan-out on read (merge high-follower accounts' posts at read time) and the hybrid. Post IDs and the follower
# count are made-up examples (the hook's 50 million is a scenario).
SCENE = KIT + r'''// Episode 76's picture: a post card, follower feed lists (short cards of post IDs), a phone that reads one,
// and a celebrity card whose posts are merged in when the feed is opened.
var NF = (function () {
  var el = G.el;
  // a feed list: a card titled FEED with post-ID rows; g.rows are the text nodes
  function feed(parent, cx, cy, title, ids, o) {
    o = o || {};
    var w = o.w || 230, lh = 40, h = 64 + ids.length * lh;
    var g = el("g", {}, parent);
    el("rect", { x: cx - w / 2, y: cy - h / 2, width: w, height: h, rx: 12, class: o.lit ? "card-fg" : "card" }, g);
    K.txt(g, cx - w / 2 + 20, cy - h / 2 + 38, title, "lab sm");
    g.rows = ids.map(function (s, i) {
      return K.txt(g, cx - w / 2 + 20, cy - h / 2 + 80 + i * lh, s, i === 0 && o.first ? "k-code" : "k-code-d");
    });
    return g;
  }
  // a post card: a small image box and two text lines, with its ID
  function post(parent, cx, cy, id, lit) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - 90, y: cy - 75, width: 180, height: 150, rx: 12, class: lit ? "card-fg" : "card" }, g);
    el("rect", { x: cx - 66, y: cy - 55, width: 132, height: 62, rx: 6, class: "card" }, g);
    el("path", { d: "M" + (cx - 66) + " " + (cy + 28) + "H" + (cx + 40), class: "k-l-on" }, g);
    K.txt(g, cx, cy + 62, id, "lab-fg mid sm");
    return g;
  }
  return { feed: feed, post: post };
})();
'''

SIMP = '''K.txt(svg, 930, 1478, "SIMPLIFIED", "lab end sm");'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): a celebrity with fifty million followers posts once. Whose feed gets it, and when?", body='''
          var star = el("g", {}, svg);
          K.person(star, 540, 1060, 1);
          K.txt(star, 540, 1170, "CELEBRITY", "lab-fg mid");
          var fol = el("g", {}, svg);
          [200, 320, 440, 640, 760, 880].forEach(function (x) { K.person(fol, x, 1300, 0.55, true); });
          K.txt(fol, 540, 1316, "…", "lab mid");
          var p = G.pill(svg, 540, 1430, "50M FOLLOWERS", { align: "mid", size: 30, h: 54 });
          K.punch(tl, star, C.posts - 0.05, 1.06);
          K.punch(tl, p, C.fifty - 0.05, 1.06);
''')
FR["02-push"] = dict(note="Fan-out on write: your new post's ID is copied into every follower's feed.", body='''
          var pc = NF.post(svg, 250, 1200, "POST 981", true);
          K.pop(tl, pc, C.post - 0.25);
          var feeds = [1060, 1210, 1360].map(function (y) { return NF.feed(svg, 790, y, "FEED", ["981"], { w: 200 }); });
          feeds.forEach(function (f, i) { K.pop(tl, f, C.follower - 0.3 + i * 0.12); });
          var ar = el("g", {}, svg);
          [1060, 1210, 1360].forEach(function (y) { K.arrow(ar, [350, 1200], [680, y]); });
          K.reveal(tl, ar, C.copied - 0.1, 0.35);
          ''' + SIMP)
FR["03-read"] = dict(note="Reading a feed is then fast: just fetch that ready-made list.", body='''
          var ph = K.phone(svg, 260, 1190, "YOU", 1.1);
          K.pop(tl, ph, C.reading - 0.25);
          var f = NF.feed(svg, 760, 1190, "YOUR FEED", ["981", "975", "960"], { lit: true, w: 260 });
          K.pop(tl, f, C.ready - 0.3);
          var ar = K.arrow(svg, [620, 1190], [330, 1190]);
          K.drawArrow(tl, ar, C.fetch - 0.1, 0.3);
          K.popIn(tl, G.pill(svg, 540, 1430, "ONE FETCH", { align: "mid", size: 30, h: 54 }), C.fast - 0.12);
''')
FR["04-celeb"] = dict(note="But a celebrity post means millions of writes at once.", body='''
          var pc = NF.post(svg, 540, 1060, "", true);
          K.txt(pc, 540, 1180, "CELEBRITY POST", "lab-fg mid");
          K.pop(tl, pc, C.celebrity - 0.25);
          var grid = el("g", {}, svg), cells = [];
          for (var r = 0; r < 3; r++) for (var c = 0; c < 12; c++) {
            cells.push(el("rect", { x: 180 + c * 62, y: 1230 + r * 52, width: 44, height: 36, rx: 6, class: "card-fg" }, grid));
          }
          tl.fromTo(cells, { opacity: 0 }, { opacity: 1, duration: 0.15, stagger: 0.02, ease: "none" }, K.at(C.millions - 0.15));
          K.popIn(tl, G.pill(svg, 540, 1430, "MILLIONS OF WRITES", { align: "mid", size: 30, h: 54 }), C.writes - 0.1);
''')
FR["05-pull"] = dict(note="Fan-out on read: celebrity posts are merged in when you open the app.", body='''
          var f = NF.feed(svg, 260, 1120, "YOUR FEED", ["981", "975"], { w: 220 });
          K.pop(tl, f, C.read - 0.25);
          var cp = NF.feed(svg, 260, 1330, "CELEBRITY", ["990"], { w: 220, lit: true, first: true });
          K.pop(tl, cp, C.celebrity - 0.25);
          var ph = K.phone(svg, 790, 1200, "OPEN THE APP", 1.1);
          var a1 = K.arrow(svg, [380, 1120], [720, 1185]);
          var a2 = K.arrow(svg, [380, 1330], [720, 1215]);
          var m = el("g", {}, svg);
          m.appendChild(a1); m.appendChild(a2);
          K.reveal(tl, m, C.merged - 0.1, 0.35);
          K.pop(tl, ph, C.open - 0.2);
''')
FR["06-mix"] = dict(note="So big feeds often mix both: push for most, pull for celebrities.", body='''
          var a = el("g", {}, svg);
          K.card(a, 320, 1150, 320, 120, "PUSH", { lit: true, size: 40 });
          K.txt(a, 320, 1260, "MOST ACCOUNTS", "lab-fg mid");
          K.pop(tl, a, C.push - 0.2);
          var b = el("g", {}, svg);
          K.card(b, 760, 1150, 320, 120, "PULL", { lit: true, size: 40 });
          K.txt(b, 760, 1260, "CELEBRITIES", "lab-fg mid");
          K.pop(tl, b, C.pull - 0.2);
          K.popIn(tl, G.pill(svg, 540, 1400, "HYBRID FEED", { align: "mid", size: 30, h: 54, outline: true }), C.both - 0.12);
          ''' + SIMP)

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"celebrity": "celebrity", "fifty": "fifty", "followers": "followers",
                                  "posts": "posts", "feed": "feed", "when": "when"}, {}),
    ("f02-push", "02-push.html", {"fan": "fan-out", "write": "write", "post": "post's", "copied": "copied",
                                  "follower": "follower's", "feed": "feed"}, {}),
    ("f03-read", "03-read.html", {"reading": "reading", "fast": "fast", "fetch": "fetch", "ready": "ready-made"}, {}),
    ("f04-celeb", "04-celeb.html", {"celebrity": "celebrity", "millions": "millions", "writes": "writes", "once": "once"}, {}),
    ("f05-pull", "05-pull.html", {"read": "read", "celebrity": "celebrity", "merged": "merged", "open": "open", "app": "app"}, {}),
    ("f06-mix", "06-mix.html", {"mix": "mix", "both": "both", "push": "push", "most": "most", "pull": "pull",
                                "celebrities": "celebrities"}, {}),
    ("f07-recap", "07-recap.html", {"precompute": "precompute", "most": "most", "merge": "merge", "famous": "famous"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "this", "follow": "follow", "n77": "seventy-seven"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"celebrity", "fifty", "million", "followers", "once"},
    {"fan-out", "write", "copied", "every", "feed"},
    {"fast", "fetch", "ready-made", "list"},
    {"celebrity", "millions", "writes"},
    {"fan-out", "read", "merged", "open"},
    {"mix", "both", "push", "pull", "celebrities"},
    {"precompute", "most", "merge", "famous"},
    {"save", "follow", "part", "seventy-seven"},
]

EPISODE = "76"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["PUSH", "READ", "LIMIT", "PULL", "MIX"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["FAN-OUT ON WRITE", "FAST READS", "THE CELEBRITY PROBLEM", "FAN-OUT ON READ", "THE HYBRID"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("precompute", 0), ("merge", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["PRECOMPUTE FOR MOST", "MERGE FOR THE FAMOUS"], ["precompute", "merge"],
            "PUSH + PULL = THE FEED", "famous")
write_close(EP, 77, "seventy-seven")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep76 templates written")
