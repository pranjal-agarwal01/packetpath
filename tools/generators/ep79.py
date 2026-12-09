import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd79-bottleneck"

# Interview method, no factual claims. Every number on screen is labelled as an example (a scenario).
SCENE = KIT + r'''// Episode 79's picture: one request's path as three boxes (load balancer, app, database), numbers under each,
// load meters against one machine's limit, and the box that runs out first.
var BN = (function () {
  var el = G.el;
  var X = [240, 540, 840], NAMES = ["LB", "APP", "DATABASE"];
  // the path: three cards with arrows between them, centred on y; returns the group
  function chain(parent, y, lit) {
    var g = el("g", {}, parent);
    X.forEach(function (x, i) {
      K.card(g, x, y, i === 2 ? 220 : 180, 96, NAMES[i], { lit: lit === undefined || lit === i, size: 28 });
    });
    K.arrow(g, [334, y], [446, y], "ln");
    K.arrow(g, [634, y], [726, y], "ln");
    return g;
  }
  return { X: X, chain: chain };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): your design works for a thousand users; at a million, something breaks first.", body='''
          var a = el("g", {}, svg);
          K.card(a, 300, 1110, 380, 150, null, { lit: true });
          K.txt(a, 300, 1105, "1,000", "k-num");
          K.txt(a, 300, 1155, "USERS", "lab mid sm");
          K.check(a, 455, 1065, 18);
          var b = el("g", {}, svg);
          K.card(b, 780, 1110, 380, 150, null, { lit: true });
          K.txt(b, 780, 1105, "1,000,000", "k-num");
          K.txt(b, 780, 1155, "USERS", "lab mid sm");
          K.qmark(b, 962, 1040, 20);
          var p = G.pill(svg, 540, 1330, "WHAT BREAKS FIRST?", { align: "mid", size: 32, h: 58 });
          K.txt(svg, 540, 1440, "FIND IT BEFORE IT FINDS YOU", "lab mid sm");
          K.punch(tl, a, C.thousand - 0.05, 1.05);
          K.punch(tl, b, C.million - 0.05, 1.05);
          K.punch(tl, p, C.breaks - 0.05, 1.06);
''')
FR["02-trace"] = dict(note="Pick one request, and follow it through every box.", body='''
          var ch = BN.chain(svg, 1180);
          K.pop(tl, ch, C.pick - 0.2);
          var pk = K.packet(svg, 22);
          var t = K.travel(tl, pk, [120, 1110], [440, 1110], C.follow - 0.1, 0.55);
          K.travel(tl, pk, [440, 1110], [740, 1110], t, 0.55);
          K.travel(tl, pk, [740, 1110], [900, 1110], t + 0.55, 0.45);
          K.pop(tl, G.pill(svg, 540, 1380, "ONE REQUEST, EVERY BOX", { align: "mid", size: 28, h: 50, outline: true }), C.box - 0.15);
''')
FR["03-count"] = dict(note="Put a rough number on each: requests per second, or data per day.", body='''
          var ch = BN.chain(svg, 1110);
          var nums = el("g", {}, svg);
          K.txt(nums, 240, 1220, "5K REQ/S", "lab-fg mid sm");
          K.txt(nums, 540, 1220, "5K REQ/S", "lab-fg mid sm");
          K.txt(nums, 840, 1220, "15K QUERIES/S", "lab-fg mid sm");
          K.pop(tl, nums, C.requests - 0.15);
          var d = G.pill(svg, 840, 1300, "+ 50 GB / DAY", { align: "mid", size: 26, h: 46, outline: true });
          K.pop(tl, d, C.data - 0.15);
          K.reveal(tl, K.txt(svg, 540, 1430, "EXAMPLE NUMBERS, ROUGH IS FINE", "lab mid sm"), C.rough - 0.1);
''')
FR["04-compare"] = dict(note="Compare each with what one machine can handle.", body='''
          K.txt(svg, 540, 1040, "LOAD VS ONE MACHINE", "lab-fg mid");
          var rows = [["LB", 0.25], ["APP", 0.45], ["DATABASE", 1.0]];
          rows.forEach(function (r, k) {
            var y = 1140 + k * 100;
            K.txt(svg, 150, y + 10, r[0], "lab-fg");
            var m = K.meter(svg, 430, y, 460, 0.01);
            tl.fromTo(m.fill, { attr: { d: "M430 " + y + "H434" } }, { attr: { d: "M430 " + y + "H" + (430 + 460 * r[1]).toFixed(0) },
              duration: 0.7, ease: "power2.out", immediateRender: false }, K.at(C.compare - 0.1 + k * 0.15));
          });
          var lim = el("g", {}, svg);
          el("path", { d: "M890 1100V1360", class: "dash" }, lim);
          K.txt(lim, 900, 1410, "ONE MACHINE'S LIMIT", "lab end sm");
          K.reveal(tl, lim, C.machine - 0.15);
''')
FR["05-find"] = dict(note="The first box over its limit is the bottleneck. Often the database.", body='''
          var ch = BN.chain(svg, 1130, 2);
          K.pop(tl, ch, C.firstbox - 0.2);
          var x = K.cross(svg, 940, 1080, 22);
          K.popIn(tl, x, C.limit - 0.1);
          K.popIn(tl, G.pill(svg, 840, 1260, "BOTTLENECK", { align: "mid", size: 32, h: 58 }), C.bottleneck - 0.12);
          K.reveal(tl, K.txt(svg, 540, 1400, "OFTEN THE DATABASE", "lab-fg mid"), C.often - 0.1);
''')
FR["06-fix"] = dict(note="Fix it, with a cache, replicas or sharding, then look for the next one.", body='''
          K.txt(svg, 540, 1040, "FIX THE DATABASE", "lab-fg mid");
          [[C.cache, "CACHE", "SKIP HOT READS"], [C.replicas, "REPLICAS", "SPREAD THE READS"], [C.sharding, "SHARDING", "SPLIT THE DATA"]].forEach(function (r, k) {
            var g = el("g", {}, svg), y = 1130 + k * 105;
            el("rect", { x: 200, y: y - 42, width: 680, height: 84, rx: 14, class: "card-fg" }, g);
            K.txt(g, 240, y + 10, r[1], "lab-fg");
            K.txt(g, 840, y + 10, r[2], "lab end sm");
            K.pop(tl, g, r[0] - 0.15);
          });
          K.pop(tl, G.pill(svg, 540, 1460, "THEN FIND THE NEXT ONE", { align: "mid", size: 28, h: 50, outline: true }), C.next - 0.15);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"design": "design", "thousand": "thousand", "million": "million",
                                  "breaks": "breaks", "find": "find"}, {}),
    ("f02-trace", "02-trace.html", {"pick": "pick", "request": "request", "follow": "follow", "box": "box"}, {}),
    ("f03-count", "03-count.html", {"rough": "rough", "number": "number", "requests": "requests",
                                    "data": "data", "day": "day"}, {}),
    ("f04-compare", "04-compare.html", {"compare": "compare", "machine": "machine", "handle": "handle"}, {}),
    ("f05-find", "05-find.html", {"firstbox": "first", "limit": "limit", "bottleneck": "bottleneck",
                                  "often": "often", "database": "database"}, {}),
    ("f06-fix", "06-fix.html", {"fix": "fix", "cache": "cache", "replicas": "replicas", "sharding": "sharding",
                                "next": "next"}, {}),
    ("f07-recap", "07-recap.html", {"follow": "follow", "count": "count", "fix": "fix", "breaks": "breaks"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "this", "follow": "follow",
                                    "n80": "eighty"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"thousand", "million", "breaks", "first", "find"},
    {"one", "request", "follow", "every", "box"},
    {"rough", "number", "requests", "second", "data", "day"},
    {"compare", "one", "machine", "handle"},
    {"first", "limit", "bottleneck", "database"},
    {"fix", "cache", "replicas", "sharding", "next"},
    {"follow", "count", "fix", "first", "breaks"},
    {"save", "follow", "part", "eighty"},
]

EPISODE = "79"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["TRACE", "COUNT", "LIMIT", "FIND", "FIX"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["FOLLOW ONE REQUEST", "PUT NUMBERS ON IT", "COMPARE WITH LIMITS", "FIND THE BOTTLENECK", "FIX, THEN REPEAT"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("follow", 0), ("count", 1), ("fix", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["FOLLOW ONE REQUEST", "COUNT EVERY BOX", "FIX THE FIRST TO BREAK"], ["follow", "count", "fix"],
            "ONE BOTTLENECK AT A TIME", "breaks")
write_close(EP, 80, "eighty")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep79 templates written")
