import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd46-card-payment"

# The generic four-party card model (shop, acquirer, network, issuer), labelled SIMPLIFIED. Authorization is real
# time and only places a hold; clearing and settlement move the money later (see SCRIPT.md's fact check).
SCENE = KIT + r'''// Episode 46's picture: the four parties in a row (shop terminal, acquirer bank, card network hub, issuer bank),
// a small request card travelling right, the answer travelling back left, and the money moving days later.
var CP = (function () {
  var el = G.el;
  // a bank: pediment, three columns, base; lit draws it white
  function bank(parent, cx, cy, label, lit) {
    var g = el("g", {}, parent), c = lit ? "card-fg" : "card";
    el("path", { d: "M" + (cx - 70) + " " + (cy - 30) + "L" + cx + " " + (cy - 72) + "L" + (cx + 70) + " " + (cy - 30) + "Z", class: c }, g);
    [-45, 0, 45].forEach(function (d) { el("rect", { x: cx + d - 10, y: cy - 22, width: 20, height: 62, class: c }, g); });
    el("rect", { x: cx - 76, y: cy + 42, width: 152, height: 16, rx: 3, class: c }, g);
    if (label) g.lab = K.txt(g, cx, cy + 104, label, lit ? "lab-fg mid sm" : "lab mid sm");
    return g;
  }
  // a payment terminal with a card above it
  function terminal(parent, cx, cy, label) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - 50, y: cy - 60, width: 100, height: 120, rx: 14, class: "card-fg" }, g);
    el("rect", { x: cx - 34, y: cy - 44, width: 68, height: 36, rx: 5, class: "ln" }, g);
    for (var r = 0; r < 2; r++) for (var c = 0; c < 3; c++) el("circle", { cx: cx - 22 + c * 22, cy: cy + 12 + r * 22, r: 5, class: "dotf" }, g);
    if (label) g.lab = K.txt(g, cx, cy + 104, label, "lab-fg mid sm");
    return g;
  }
  // a card: rounded rectangle, chip, stripe
  function card(parent, cx, cy, s) {
    s = s || 1;
    var g = el("g", {}, parent);
    el("rect", { x: cx - 60 * s, y: cy - 38 * s, width: 120 * s, height: 76 * s, rx: 9 * s, class: "cp-card" }, g);
    el("rect", { x: cx - 44 * s, y: cy - 16 * s, width: 24 * s, height: 18 * s, rx: 3, class: "cp-chip" }, g);
    el("path", { d: "M" + (cx - 44 * s) + " " + (cy + 20 * s) + "H" + (cx + 30 * s), class: "ln" }, g);
    return g;
  }
  // the network: a hub with six spokes
  function hub(parent, cx, cy, label, lit) {
    var g = el("g", {}, parent);
    for (var k = 0; k < 6; k++) {
      var a = k * Math.PI / 3;
      el("path", { d: "M" + cx + " " + cy + "L" + (cx + 62 * Math.cos(a)).toFixed(1) + " " + (cy + 62 * Math.sin(a)).toFixed(1), class: "ln" }, g);
      el("circle", { cx: (cx + 62 * Math.cos(a)).toFixed(1), cy: (cy + 62 * Math.sin(a)).toFixed(1), r: 8, class: lit ? "fg" : "dotf" }, g);
    }
    el("circle", { cx: cx, cy: cy, r: 26, class: lit ? "card-fg" : "card" }, g);
    if (label) g.lab = K.txt(g, cx, cy + 104, label, lit ? "lab-fg mid sm" : "lab mid sm");
    return g;
  }
  // the four parties in a row at y; returns them (x = 150, 390, 660, 910)
  var XS = [150, 390, 660, 910];
  function row(parent, y, lit) {
    lit = lit || [];
    return [terminal(parent, XS[0], y, "SHOP"), bank(parent, XS[1], y, "ACQUIRER", lit.indexOf(1) >= 0),
      hub(parent, XS[2], y, "NETWORK", lit.indexOf(2) >= 0), bank(parent, XS[3], y, "YOUR BANK", lit.indexOf(3) >= 0)];
  }
  return { bank: bank, terminal: terminal, card: card, hub: hub, row: row, XS: XS };
})();
'''

SIMP = '''K.txt(svg, 930, 1478, "SIMPLIFIED", "lab end sm");'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): your tap doesn't move money; it asks one question across four companies.", body='''
          var c = CP.card(svg, 540, 1060, 1.3);
          var q = K.qmark(svg, 660, 1010, 26);
          var parties = el("g", {}, svg);
          CP.row(parties, 1260, [1, 2, 3]);
          var no = G.pill(svg, 540, 1450, "NO MONEY MOVES YET", { align: "mid", size: 30, h: 54 });
          K.punch(tl, no, C.money - 0.05, 1.06);
          K.punch(tl, q, C.question - 0.05, 1.15);
          K.punch(tl, parties, C.four - 0.05, 1.03);
''')
FR["02-tap"] = dict(note="You tap. The terminal sends the card details and the amount to the shop's bank, the acquirer.", body='''
          var t = CP.terminal(svg, 250, 1200, "SHOP TERMINAL");
          var c = CP.card(svg, 250, 1060, 0.8);
          tl.fromTo(c, { y: -40, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, ease: "power2.out" }, K.at(C.tap - 0.25));
          var a = CP.bank(svg, 820, 1200, "ACQUIRER (SHOP'S BANK)", true);
          var req = el("g", {}, svg);
          K.card(req, 540, 1140, 290, 90, null, { lit: true });
          K.txt(req, 540, 1132, "CARD + AMOUNT", "lab-fg mid sm");
          K.txt(req, 540, 1162, "₹ 450", "lab mid sm");
          K.pop(tl, req, C.details - 0.2);
          var ar = K.arrow(svg, [320, 1230], [720, 1230]);
          K.drawArrow(tl, ar, C.sends - 0.1, 0.5);
          K.reveal(tl, a, C.acquirer - 0.3);
          ''' + SIMP)
FR["03-network"] = dict(note="The acquirer passes the request to the card network, like Visa, Mastercard or RuPay.", body='''
          var a = CP.bank(svg, 240, 1170, "ACQUIRER", true);
          var h = CP.hub(svg, 780, 1170, "CARD NETWORK", true);
          var ar = K.arrow(svg, [340, 1170], [680, 1170]);
          K.drawArrow(tl, ar, C.passes - 0.1, 0.5);
          K.reveal(tl, h, C.network - 0.3);
          var names = el("g", {}, svg);
          [["VISA", 290], ["MASTERCARD", 540], ["RUPAY", 790]].forEach(function (n) {
            G.pill(names, n[1], 1400, n[0], { align: "mid", size: 26, h: 46, outline: true });
          });
          K.pop(tl, names, C.visa - 0.2);
          ''' + SIMP)
FR["04-issuer"] = dict(note="The network routes it to the issuer, your bank. It checks the card, your balance and fraud signals.", body='''
          var h = CP.hub(svg, 220, 1130, "NETWORK", true);
          var b = CP.bank(svg, 760, 1130, "ISSUER (YOUR BANK)", true);
          var ar = K.arrow(svg, [300, 1130], [670, 1130]);
          K.drawArrow(tl, ar, C.routes - 0.1, 0.45);
          K.reveal(tl, b, C.issuer - 0.3);
          [["CARD", C.card], ["BALANCE", C.balance], ["FRAUD SIGNALS", C.fraud]].forEach(function (r, i) {
            var g = el("g", {}, svg), y = 1320 + i * 60;
            K.check(g, 340, y - 10, 18);
            K.txt(g, 380, y, r[0], "lab-fg");
            K.pop(tl, g, r[1] - 0.15);
          });
''')
FR["05-answer"] = dict(note="Your bank says approve and holds the amount. The answer travels back the same way.", body='''
          var parties = CP.row(svg, 1120, [1, 2, 3]);
          var ok = G.pill(svg, 910, 1320, "APPROVED", { align: "mid", size: 28, h: 50 });
          K.popIn(tl, ok, C.approve - 0.12);
          var hold = G.pill(svg, 910, 1390, "HOLD ₹ 450", { align: "mid", size: 26, h: 46, outline: true });
          K.pop(tl, hold, C.holds - 0.15);
          var back = K.arrow(svg, [840, 1250], [200, 1250]);
          K.drawArrow(tl, back, C.back - 0.25, 0.8);
          var done = el("g", {}, svg);
          K.check(done, 130, 1310, 18);
          K.txt(done, 162, 1320, "ON SCREEN", "lab-fg");
          K.reveal(tl, done, C.way - 0.1);
''')
FR["06-settle"] = dict(note="The money moves later. In clearing and settlement, the banks pay each other within a few days.", body='''
          var b1 = CP.bank(svg, 230, 1150, "YOUR BANK", true);
          var b2 = CP.bank(svg, 850, 1150, "SHOP'S BANK", true);
          var coin = el("g", {}, svg);
          el("circle", { cx: 0, cy: 0, r: 30, class: "card-fg" }, coin);
          K.txt(coin, 0, 11, "₹", "lab-fg mid");
          K.travel(tl, coin, [330, 1130], [750, 1130], C.money - 0.1, 1.0);
          var steps = el("g", {}, svg);
          G.pill(steps, 360, 1360, "CLEARING", { align: "mid", size: 26, h: 46, outline: true });
          K.txt(steps, 540, 1369, "→", "lab-fg mid");
          G.pill(steps, 740, 1360, "SETTLEMENT", { align: "mid", size: 26, h: 46 });
          K.pop(tl, steps, C.clearing - 0.2);
          K.popIn(tl, G.pill(svg, 540, 1440, "WITHIN A FEW DAYS", { align: "mid", size: 26, h: 46, outline: true }), C.few - 0.15);
''')

CSS = '''
.cp-card { fill: #0b0b0b; stroke: #f2f2f0; stroke-width: 3; }
.cp-chip { fill: #f2f2f0; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"tap": "tap", "money": "money", "question": "question", "four": "four",
                                  "companies": "companies"}, {}),
    ("f02-tap", "02-tap.html", {"tap": "tap", "terminal": "terminal", "sends": "sends", "details": "details",
                                "amount": "amount", "acquirer": "acquirer"}, {}),
    ("f03-network", "03-network.html", {"acquirer": "acquirer", "passes": "passes", "network": "network",
                                        "visa": "visa", "rupay": "rupay"}, {}),
    ("f04-issuer", "04-issuer.html", {"network": "network", "routes": "routes", "issuer": "issuer",
                                      "card": "card", "balance": "balance", "fraud": "fraud"}, {}),
    ("f05-answer", "05-answer.html", {"approve": "approve", "holds": "holds", "amount": "amount",
                                      "back": "back", "way": "way"}, {}),
    ("f06-settle", "06-settle.html", {"money": "money", "later": "later", "clearing": "clearing",
                                      "settlement": "settlement", "few": "few"}, {}),
    ("f07-recap", "07-recap.html", {"question": "question", "companies": "companies", "seconds": "seconds",
                                    "follows": "follows"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n47": "forty-seven"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"tap", "money", "question", "four", "companies"},
    {"tap", "terminal", "details", "amount", "acquirer"},
    {"acquirer", "network", "visa", "mastercard", "rupay"},
    {"issuer", "bank", "card", "balance", "fraud"},
    {"approve", "holds", "amount", "back"},
    {"money", "later", "clearing", "settlement", "few", "days"},
    {"question", "four", "companies", "seconds", "money", "later"},
    {"save", "follow", "part", "forty-seven"},
]

EPISODE = "46"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["TAP", "NET", "ISSUER", "ANSWER", "SETTLE"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["TAP AT THE SHOP", "THE CARD NETWORK", "YOUR BANK CHECKS", "THE ANSWER", "MONEY MOVES LATER"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("question", 0), ("companies", 1), ("seconds", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["ONE QUESTION", "FOUR COMPANIES", "AN ANSWER IN SECONDS"], ["question", "companies", "seconds"],
            "THE MONEY FOLLOWS LATER", "follows")
write_close(EP, 47, "forty-seven")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS + CSS)
print("ep46 templates written")
