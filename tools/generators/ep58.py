import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd58-hash-vs-encrypt"

# Concept episode. The hash strings on screen are the real SHA-256 digests of "hello" and "hellO", shortened with "…"
# (labelled SHA-256, SHORTENED).
SCENE = KIT + r'''// Episode 58's picture: encryption as a two-way street through a lock (with a key), hashing as a one-way street
// into a fingerprint card (no key, a crossed-out way back).
var HE = (function () {
  var el = G.el;
  // a fingerprint: a few nested arcs inside a small rounded card
  function print(parent, cx, cy, label) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - 70, y: cy - 70, width: 140, height: 140, rx: 16, class: "card-fg" }, g);
    [14, 26, 38, 50].forEach(function (r) {
      el("path", { d: "M" + (cx - r) + " " + (cy + 30) + "V" + cy + "A" + r + " " + r + " 0 0 1 " + (cx + r) + " " + cy + "V" + (cy + 30), class: "he-arc" }, g);
    });
    if (label) g.lab = K.txt(g, cx, cy + 116, label, "lab-fg mid sm");
    return g;
  }
  // a data card: a short line of text in a card
  function data(parent, cx, cy, text, lit) {
    var g = el("g", {}, parent);
    K.card(g, cx, cy, 230, 80, null, { lit: lit !== false });
    K.txt(g, cx, cy + 10, text, "k-code mid");
    return g;
  }
  return { print: print, data: data };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): never encrypt passwords, hash them.", body='''
          var top = el("g", {}, svg);
          HE.data(top, 210, 1080, "pa55word");
          K.lock(top, 540, 1080, 1);
          K.key(top, 540, 1150, 0.8);
          HE.data(top, 870, 1080, "x9#Lq…", false);
          K.cross(top, 960, 1030, 20);
          K.txt(top, 540, 1220, "ENCRYPT: KEY BRINGS IT BACK", "lab mid sm");
          var bot = el("g", {}, svg);
          HE.data(bot, 210, 1340, "pa55word");
          K.arrow(bot, [340, 1340], [700, 1340]);
          HE.print(bot, 830, 1340, null);
          K.check(bot, 920, 1280, 20);
          K.txt(bot, 540, 1462, "HASH: NO WAY BACK", "lab-fg mid");
          K.punch(tl, top, C.encrypt - 0.05, 1.03);
          K.punch(tl, bot, C.hash - 0.05, 1.04);
''')
FR["02-encrypt"] = dict(note="Encryption locks data with a key. With the key, you can turn it back into the original.", body='''
          var a = HE.data(svg, 200, 1100, "hello");
          var lk = K.lock(svg, 540, 1100, 1.1);
          var b = HE.data(svg, 880, 1100, "q7#Vz…", false);
          var go = K.arrow(svg, [320, 1100], [490, 1100]);
          var go2 = K.arrow(svg, [590, 1100], [760, 1100]);
          K.drawArrow(tl, go, C.locks - 0.15, 0.3);
          K.drawArrow(tl, go2, C.locks + 0.1, 0.3);
          var k = K.key(svg, 540, 1210, 1);
          K.pop(tl, k, C.key - 0.15);
          var back = K.arrow(svg, [760, 1330], [320, 1330]);
          K.drawArrow(tl, back, C.back - 0.2, 0.6);
          var orig = HE.data(svg, 200, 1420, "hello");
          K.pop(tl, orig, C.original - 0.2);
          K.txt(svg, 880, 1430, "SAME KEY, OR ITS PAIR", "lab end sm");
''')
FR["03-hash"] = dict(note="Hashing turns data into a fixed-length fingerprint. There's no key, and no way back.", body='''
          var a = HE.data(svg, 200, 1130, "hello");
          var go = K.arrow(svg, [320, 1130], [660, 1130]);
          K.txt(svg, 490, 1100, "HASH", "lab-fg mid sm");
          var f = HE.print(svg, 820, 1130, "FIXED LENGTH");
          K.drawArrow(tl, go, C.hashing - 0.1, 0.4);
          K.pop(tl, f, C.fingerprint - 0.2);
          var nk = el("g", {}, svg);
          K.key(nk, 300, 1380, 0.9, true);
          K.cross(nk, 360, 1350, 18);
          K.txt(nk, 300, 1450, "NO KEY", "lab-fg mid sm");
          K.pop(tl, nk, C.key - 0.2);
          var nb = el("g", {}, svg);
          K.arrow(nb, [880, 1380], [600, 1380], "ln");
          K.cross(nb, 740, 1380, 20);
          K.txt(nb, 740, 1450, "NO WAY BACK", "lab-fg mid sm");
          K.pop(tl, nb, C.back - 0.2);
''')
FR["04-avalanche"] = dict(note="Same input, same hash. Change one letter, and the hash looks completely different.", body='''
          var r1 = el("g", {}, svg);
          K.txt(r1, 170, 1100, "hello", "k-code");
          K.txt(r1, 910, 1100, "2cf24d…9824", "k-code end");
          var r2 = el("g", {}, svg);
          K.txt(r2, 170, 1170, "hello", "k-code");
          K.txt(r2, 910, 1170, "2cf24d…9824", "k-code end");
          K.pop(tl, r1, C.same - 0.2);
          K.pop(tl, r2, C.hash - 0.2);
          var r3 = el("g", {}, svg);
          K.txt(r3, 170, 1330, "hellO", "k-code");
          K.txt(r3, 910, 1330, "04a6f5…b770", "k-code end");
          K.pop(tl, r3, C.letter - 0.2);
          K.popIn(tl, G.pill(svg, 540, 1430, "ONE LETTER, NEW HASH", { align: "mid", size: 26, h: 46 }), C.different - 0.2);
          K.txt(svg, 170, 1478, "SHA-256, SHORTENED", "lab sm");
''')
FR["05-use-enc"] = dict(note="So use encryption when you need the data back, like messages or files you'll open later.", body='''
          K.lock(svg, 540, 1060, 1);
          K.txt(svg, 540, 1140, "ENCRYPT WHEN YOU NEED IT BACK", "lab-fg mid");
          var m = el("g", {}, svg);
          K.envelope(m, 330, 1300, 170, true);
          K.txt(m, 330, 1420, "MESSAGES", "lab-fg mid sm");
          K.pop(tl, m, C.messages - 0.2);
          var f = el("g", {}, svg);
          K.page(f, 750, 1300, { lit: true });
          K.txt(f, 750, 1420, "FILES", "lab-fg mid sm");
          K.pop(tl, f, C.files - 0.2);
''')
FR["06-use-hash"] = dict(note="Use hashing when you only need to check, like passwords, with a slow hash such as bcrypt and a salt.", body='''
          var f = HE.print(svg, 540, 1060, null);
          K.txt(svg, 540, 1175, "HASH WHEN YOU ONLY CHECK", "lab-fg mid");
          var row = el("g", {}, svg);
          K.txt(row, 170, 1270, "login hash", "k-code-d");
          K.txt(row, 540, 1270, "=", "k-code mid");
          K.txt(row, 910, 1270, "stored hash", "k-code-d end");
          K.check(row, 540, 1330, 18);
          K.pop(tl, row, C.passwords - 0.2);
          var s = el("g", {}, svg);
          G.pill(s, 380, 1430, "SLOW: BCRYPT", { align: "mid", size: 24, h: 44 });
          G.pill(s, 720, 1430, "+ A SALT", { align: "mid", size: 24, h: 44, outline: true });
          K.pop(tl, s, C.slow - 0.2);
''')

CSS = '''
.he-arc { fill: none; stroke: #f2f2f0; stroke-width: 3.5; stroke-linecap: round; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"never": "never", "encrypt": "encrypt", "passwords": "passwords",
                                  "hash": "hash", "difference": "difference"}, {}),
    ("f02-encrypt", "02-encrypt.html", {"encryption": "encryption", "locks": "locks", "key": "key",
                                        "back": "back", "original": "original"}, {}),
    ("f03-hash", "03-hash.html", {"hashing": "hashing", "fixed-length": "fixed-length",
                                  "fingerprint": "fingerprint", "key": "key", "back": "back"}, {}),
    ("f04-avalanche", "04-avalanche.html", {"same": "same", "hash": "hash", "letter": "letter",
                                            "different": "different"}, {}),
    ("f05-use-enc", "05-use-enc.html", {"encryption": "encryption", "back": "back", "messages": "messages",
                                        "files": "files", "later": "later"}, {}),
    ("f06-use-hash", "06-use-hash.html", {"hashing": "hashing", "check": "check", "passwords": "passwords",
                                          "slow": "slow", "bcrypt": "bcrypt", "salt": "salt"}, {}),
    ("f07-recap", "07-recap.html", {"encryption": "encryption", "hashing": "hashing", "checks": "checks",
                                    "never": "never"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n59": "fifty-nine"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"never", "encrypt", "passwords", "hash", "difference"},
    {"encryption", "locks", "key", "back", "original"},
    {"hashing", "fixed-length", "fingerprint", "no", "key", "back"},
    {"same", "hash", "one", "letter", "different"},
    {"encryption", "back", "messages", "files"},
    {"hashing", "check", "passwords", "slow", "bcrypt", "salt"},
    {"encryption", "back", "hashing", "checks", "never", "passwords"},
    {"save", "follow", "part", "fifty-nine"},
]

EPISODE = "58"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["LOCK", "HASH", "1 CHAR", "FILES", "PASSWD"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["ENCRYPTION", "HASHING", "ONE LETTER CHANGES ALL", "WHEN TO ENCRYPT", "WHEN TO HASH"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("encryption", 0), ("hashing", 1), ("never", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["ENCRYPTION: GIVES IT BACK", "HASHING: ONLY CHECKS"], ["encryption", "hashing"],
            "NEVER ENCRYPT PASSWORDS", "never")
write_close(EP, 59, "fifty-nine")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS + CSS)
print("ep58 templates written")
