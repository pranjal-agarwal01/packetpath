import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd80-acid"

# Standard ACID definitions (Haerder and Reuter 1983; PostgreSQL docs, "Transactions"). The 500 rupees and the
# balances are a scenario. Isolation is shown as "can't see it half done" (uncommitted changes), nothing stronger.
SCENE = KIT + r'''// Episode 80's picture: two accounts (you and a friend), the transaction as a dashed box around both steps, and
// one small picture per letter of ACID.
var AC = (function () {
  var el = G.el;
  // an account card: name on top, balance below
  function acct(parent, cx, cy, name, bal) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - 160, y: cy - 70, width: 320, height: 140, rx: 14, class: "card-fg" }, g);
    K.txt(g, cx, cy - 18, name, "lab mid");
    g.bal = K.txt(g, cx, cy + 40, bal, "k-code mid");
    g.bal.setAttribute("text-anchor", "middle");
    return g;
  }
  // one step row of the transaction
  function step(parent, y, n, text) {
    var g = el("g", {}, parent);
    K.txt(g, 220, y, n, "lab");
    K.txt(g, 280, y, text, "k-code");
    return g;
  }
  return { acct: acct, step: step };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): you send a friend 500 rupees, the app crashes halfway, your money is still safe.", body='''
          AC.acct(svg, 260, 1110, "YOU", "1,000");
          AC.acct(svg, 820, 1110, "FRIEND", "200");
          K.arrow(svg, [440, 1110], [640, 1110], "ln-fg");
          K.txt(svg, 540, 1080, "500", "lab-fg mid sm");
          var x = K.cross(svg, 540, 1170, 26);
          K.txt(svg, 540, 1240, "CRASH, HALFWAY", "lab mid sm");
          var p = G.pill(svg, 540, 1380, "YOUR MONEY IS STILL SAFE", { align: "mid", size: 30, h: 56 });
          K.txt(svg, 540, 1470, "EXAMPLE: 500 RUPEES", "lab mid sm");
          K.punch(tl, x, C.crashes - 0.05, 1.2);
          K.punch(tl, p, C.safe - 0.05, 1.06);
''')
FR["02-txn"] = dict(note="A transaction groups both steps: take from you, add to your friend.", body='''
          var box = K.card(svg, 540, 1210, 820, 320, null, { dash: true });
          K.txt(box, 170, 1030, "ONE TRANSACTION", "lab-fg");
          K.pop(tl, box, C.transaction - 0.2);
          K.pop(tl, AC.step(svg, 1170, "1", "YOU     - 500"), C.take - 0.15);
          K.pop(tl, AC.step(svg, 1270, "2", "FRIEND  + 500"), C.add - 0.15);
''')
FR["03-atomic"] = dict(note="Atomic: both happen, or neither does. A crash rolls it back.", body='''
          [[C.both, "BOTH STEPS HAPPEN", true], [C.neither, "NEITHER HAPPENS", true]].forEach(function (r, k) {
            var g = el("g", {}, svg), y = 1090 + k * 120;
            el("rect", { x: 160, y: y - 46, width: 760, height: 92, rx: 14, class: "card-fg" }, g);
            K.txt(g, 200, y + 10, r[1], "lab-fg");
            K.check(g, 860, y, 22);
            K.pop(tl, g, r[0] - 0.15);
          });
          var half = el("g", {}, svg);
          K.txt(half, 200, 1340, "HALF DONE", "lab");
          K.cross(half, 860, 1330, 22);
          K.pop(tl, half, C.neither + 0.3);
          K.popIn(tl, G.pill(svg, 540, 1450, "CRASH → ROLL BACK", { align: "mid", size: 30, h: 54 }), C.rolls - 0.12);
''')
FR["04-consistent"] = dict(note="Consistent: rules like no negative balance still hold after.", body='''
          var rule = K.card(svg, 540, 1080, 760, 100, "RULE: NO NEGATIVE BALANCE", { lit: true, size: 30 });
          K.pop(tl, rule, C.rules - 0.15);
          var bad = el("g", {}, svg);
          K.txt(bad, 200, 1250, "YOU: 300 - 500 = -200", "k-code-d");
          K.cross(bad, 880, 1240, 22);
          K.pop(tl, bad, C.negative - 0.1);
          K.pop(tl, G.pill(svg, 540, 1400, "REFUSED. THE RULE STILL HOLDS", { align: "mid", size: 26, h: 48, outline: true }), C.hold - 0.15);
''')
FR["05-isolated"] = dict(note="Isolated: other transactions can't see it half done.", body='''
          var box = K.card(svg, 330, 1180, 380, 260, null, { dash: true });
          K.txt(box, 330, 1150, "HALF DONE", "lab-fg mid");
          K.txt(box, 330, 1210, "YOU - 500", "k-code-d mid").setAttribute("text-anchor", "middle");
          K.pop(tl, box, C.isolated - 0.2);
          var other = el("g", {}, svg);
          K.card(other, 830, 1180, 220, 120, "OTHER", { lit: true, size: 28 });
          K.txt(other, 830, 1290, "TRANSACTIONS", "lab mid sm");
          K.pop(tl, other, C.other - 0.15);
          var look = el("g", {}, svg);
          K.arrow(look, [710, 1180], [540, 1180], "ln");
          K.cross(look, 625, 1180, 20);
          K.pop(tl, look, C.see - 0.15);
          K.reveal(tl, K.txt(svg, 540, 1430, "THEY SEE BEFORE, OR AFTER", "lab-fg mid"), C.done - 0.1);
''')
FR["06-durable"] = dict(note="Durable: once it says done, a crash can't undo it.", body='''
          var d = el("g", {}, svg);
          K.db(d, 300, 1080, 110, 130, "SAVED TO DISK", true);
          K.check(d, 400, 1060, 22);
          K.pop(tl, d, C.done - 0.2);
          var c = el("g", {}, svg);
          K.cross(c, 760, 1150, 30);
          K.txt(c, 760, 1230, "CRASH", "lab-fg mid");
          K.pop(tl, c, C.crash - 0.12);
          K.popIn(tl, G.pill(svg, 540, 1430, "STILL THERE AFTER RESTART", { align: "mid", size: 28, h: 52 }), C.undo - 0.1);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"send": "send", "rupees": "rupees", "crashes": "crashes",
                                  "halfway": "halfway", "money": "money", "safe": "safe"}, {}),
    ("f02-txn", "02-txn.html", {"transaction": "transaction", "both": "both", "take": "take", "add": "add",
                                "friend": "friend"}, {}),
    ("f03-atomic", "03-atomic.html", {"atomic": "atomic", "both": "both", "neither": "neither",
                                      "crash": "crash", "rolls": "rolls"}, {}),
    ("f04-consistent", "04-consistent.html", {"consistent": "consistent", "rules": "rules",
                                              "negative": "negative", "hold": "hold"}, {}),
    ("f05-isolated", "05-isolated.html", {"isolated": "isolated", "other": "other", "see": "see",
                                          "done": "done"}, {}),
    ("f06-durable", "06-durable.html", {"durable": "durable", "done": "done", "crash": "crash",
                                        "undo": "undo"}, {}),
    ("f07-recap", "07-recap.html", {"all": "all", "rules": "rules", "unseen": "unseen", "saved": "saved",
                                    "acid": "acid"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "this", "follow": "follow",
                                    "n81": "eighty-one"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"500", "rupees", "crashes", "halfway", "safe"},
    {"transaction", "both", "take", "add"},
    {"atomic", "both", "neither", "crash", "back"},
    {"consistent", "rules", "negative", "hold"},
    {"isolated", "can't", "see", "half"},
    {"durable", "done", "crash", "undo"},
    {"all", "nothing", "rules", "unseen", "saved", "acid"},
    {"save", "follow", "part", "eighty-one"},
]

EPISODE = "80"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["TXN", "ATOMIC", "RULES", "ALONE", "SAVED"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["ONE TRANSACTION", "A · ATOMIC", "C · CONSISTENT", "I · ISOLATED", "D · DURABLE"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("all", 1), ("rules", 2), ("unseen", 3), ("saved", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["A · ALL OR NOTHING", "C · RULES KEPT", "I · UNSEEN", "D · SAVED"], ["all", "rules", "unseen", "saved"],
            "THAT IS ACID", "acid")
write_close(EP, 81, "eighty-one")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep80 templates written")
