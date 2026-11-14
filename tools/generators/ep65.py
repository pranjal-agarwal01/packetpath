import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd65-sym-asym"

# Symmetric (one shared key, fast) vs asymmetric (key pair, slower); TLS 1.3 uses public-key maths to agree on shared
# secrets, then symmetric ciphers for the data (RFC 8446). No key is shown being "sent" in the HTTPS panel.
SCENE = KIT + r'''// Episode 65's pictures: two people, Alice and Bob style but unnamed, with keys and a padlocked box between them.
var EN = (function () {
  var el = G.el;
  // a small box with a padlock on its front, centred on (cx, cy)
  function box(parent, cx, cy, open) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - 70, y: cy - 50, width: 140, height: 100, rx: 10, class: "card-fg" }, g);
    if (!open) K.lock(g, cx, cy + 6, 0.8);
    return g;
  }
  return { box: box };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): never send a shared key in the open; HTTPS uses two kinds of encryption.", body='''
          var bad = el("g", {}, svg);
          K.person(bad, 170, 1110, 0.7);
          K.person(bad, 910, 1110, 0.7);
          K.arrow(bad, [250, 1110], [830, 1110], "ln");
          K.key(bad, 540, 1090, 1.1);
          K.cross(bad, 640, 1060, 20);
          K.txt(bad, 540, 1180, "KEY SENT IN THE OPEN", "lab mid sm");
          var two = el("g", {}, svg);
          K.card(two, 330, 1360, 340, 110, "SYMMETRIC", { lit: true, size: 30 });
          K.card(two, 750, 1360, 340, 110, "ASYMMETRIC", { lit: true, size: 30 });
          K.txt(svg, 540, 1480, "HTTPS USES BOTH", "lab-fg mid");
          K.punch(tl, bad, C.open - 0.05, 1.04);
          K.punch(tl, two, C.two - 0.05, 1.05);
''')
FR["02-sym"] = dict(note="Symmetric means one key locks and unlocks. It's fast, so it handles the bulk of your data.", body='''
          var k = K.key(svg, 200, 1150, 1.5);
          K.pop(tl, k, C.key - 0.15);
          var a1 = K.arrow(svg, [290, 1150], [420, 1150]);
          var b = EN.box(svg, 540, 1150);
          var a2 = K.arrow(svg, [660, 1150], [790, 1150]);
          var k2 = K.key(svg, 880, 1150, 1.5);
          K.drawArrow(tl, a1, C.locks - 0.15);
          K.pop(tl, b, C.locks - 0.1);
          K.drawArrow(tl, a2, C.unlocks - 0.15);
          K.pop(tl, k2, C.unlocks - 0.05);
          K.pop(tl, K.txt(svg, 540, 1260, "THE SAME KEY BOTH WAYS", "lab-fg mid"), C.one + 0.2);
          K.popIn(tl, G.pill(svg, 540, 1400, "FAST · BULK DATA (E.G. AES)", { align: "mid", size: 28, h: 52 }), C.fast - 0.1);
''')
FR["03-problem"] = dict(note="The problem: both sides need that same key, and anyone who sees it in transit can read everything.", body='''
          var p1 = K.person(svg, 170, 1130, 0.75), p2 = K.person(svg, 910, 1130, 0.75);
          var ln = K.arrow(svg, [250, 1130], [830, 1130], "ln");
          var k = K.key(svg, 0, 0, 1.1);
          k.setAttribute("opacity", "0");
          K.travel(tl, k, [300, 1110], [780, 1110], C.same - 0.1, 1.2);
          var spy = el("g", {}, svg);
          K.person(spy, 540, 1350, 0.7, true);
          K.txt(spy, 540, 1460, "ANYONE WATCHING", "lab mid sm");
          K.pop(tl, spy, C.anyone - 0.2);
          K.pop(tl, G.pill(svg, 540, 1240, "READS EVERYTHING", { align: "mid", size: 26, h: 46 }), C.everything - 0.15);
''')
FR["04-asym"] = dict(note="Asymmetric means a key pair. Anyone can lock with the public key. Only the private key unlocks.", body='''
          var pub = el("g", {}, svg);
          K.key(pub, 200, 1080, 1.3);
          K.txt(pub, 200, 1150, "PUBLIC", "lab-fg mid");
          var pri = el("g", {}, svg);
          K.key(pri, 880, 1080, 1.3);
          K.txt(pri, 880, 1150, "PRIVATE", "lab-fg mid");
          K.pop(tl, pub, C.pair - 0.2);
          K.pop(tl, pri, C.pair + 0.1);
          var b = EN.box(svg, 540, 1300);
          var a1 = K.arrow(svg, [240, 1190], [450, 1270]);
          var a2 = K.arrow(svg, [630, 1270], [840, 1190]);
          K.drawArrow(tl, a1, C.lock - 0.15);
          K.pop(tl, b, C.lock - 0.05);
          K.pop(tl, K.txt(svg, 280, 1420, "ANYONE CAN LOCK", "lab mid sm"), C.anyone - 0.15);
          K.drawArrow(tl, a2, C.unlocks - 0.2);
          K.pop(tl, K.txt(svg, 800, 1420, "ONLY THIS UNLOCKS", "lab-fg mid sm"), C.only - 0.15);
''')
FR["05-slow"] = dict(note="That solves sharing, but it's much slower, so it doesn't carry the bulk data.", body='''
          var ok = el("g", {}, svg);
          K.check(ok, 200, 1100, 24);
          K.txt(ok, 245, 1110, "SAFE TO SHARE", "lab-fg");
          K.pop(tl, ok, C.sharing - 0.15);
          var rows = el("g", {}, svg);
          K.txt(rows, 150, 1250, "SYMMETRIC", "lab-fg");
          var m1 = K.meter(rows, 420, 1240, 480, 1);
          K.txt(rows, 150, 1350, "ASYMMETRIC", "lab-fg");
          var m2 = K.meter(rows, 420, 1340, 480, 0.08);
          K.txt(rows, 940, 1215, "SPEED", "lab end sm");
          K.pop(tl, rows, C.slower - 0.2);
          K.pop(tl, G.pill(svg, 540, 1470, "NOT FOR BULK DATA", { align: "mid", size: 28, h: 50, outline: true }), C.bulk - 0.15);
''')
FR["06-both"] = dict(note="So HTTPS uses both: asymmetric math to agree on a shared key, then symmetric for everything after.", body='''
          var b = K.browser(svg, 200, 1130, 200, 140, "BROWSER");
          var s = K.server(svg, 880, 1080, 100, "SERVER");
          var hs = el("g", {}, svg);
          K.arrow(hs, [310, 1100], [800, 1100], "ln");
          K.arrow(hs, [800, 1150], [310, 1150], "ln");
          K.txt(hs, 555, 1080, "ASYMMETRIC MATH", "lab mid sm");
          K.pop(tl, hs, C.asymmetric - 0.2);
          var sk = el("g", {}, svg);
          K.key(sk, 200, 1320, 1.1);
          K.key(sk, 880, 1320, 1.1);
          K.txt(sk, 540, 1330, "SAME SHARED KEY, NEVER SENT", "lab-fg mid sm");
          K.pop(tl, sk, C.shared - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1460, "THEN SYMMETRIC FOR EVERYTHING", { align: "mid", size: 26, h: 48 }), C.symmetric - 0.1);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"shared": "shared", "key": "key", "open": "open", "https": "https",
                                  "two": "two", "encryption": "encryption"}, {}),
    ("f02-sym", "02-sym.html", {"symmetric": "symmetric", "one": "one", "key": "key", "locks": "locks",
                                "unlocks": "unlocks", "fast": "fast", "bulk": "bulk"}, {}),
    ("f03-problem", "03-problem.html", {"problem": "problem", "same": "same", "key": "key", "anyone": "anyone",
                                        "transit": "transit", "everything": "everything"}, {}),
    ("f04-asym", "04-asym.html", {"asymmetric": "asymmetric", "pair": "pair", "anyone": "anyone", "lock": "lock",
                                  "public": "public", "only": "only", "private": "private", "unlocks": "unlocks"}, {}),
    ("f05-slow", "05-slow.html", {"solves": "solves", "sharing": "sharing", "slower": "slower",
                                  "bulk": "bulk"}, {}),
    ("f06-both", "06-both.html", {"https": "https", "both": "both", "asymmetric": "asymmetric",
                                  "shared": "shared", "symmetric": "symmetric", "everything": "everything"}, {}),
    ("f07-recap", "07-recap.html", {"fast": "fast", "pair": "pair", "share": "share", "both": "both"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n66": "sixty-six"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"never", "shared", "key", "open", "two"},
    {"symmetric", "one", "key", "fast", "bulk"},
    {"problem", "same", "anyone", "everything"},
    {"asymmetric", "pair", "public", "only", "private"},
    {"solves", "sharing", "slower", "bulk"},
    {"both", "asymmetric", "shared", "symmetric"},
    {"one", "fast", "pair", "safe", "share", "both"},
    {"save", "follow", "part", "sixty-six"},
]

EPISODE = "65"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["SYM", "SHARE?", "PAIR", "SLOW", "BOTH"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["SYMMETRIC", "THE SHARING PROBLEM", "ASYMMETRIC", "THE COST", "HTTPS USES BOTH"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("fast", 0), ("pair", 2), ("both", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["ONE KEY → FAST", "KEY PAIR → SAFE TO SHARE", "HTTPS → BOTH"], ["fast", "pair", "both"],
            "SHARE SAFELY, THEN GO FAST", "both")
write_close(EP, 66, "sixty-six")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep65 templates written")
