import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd60-fastag"

# Facts follow IHMCL's NETC Procedural Guidelines v2.1 (the NETC payment system transaction process). Tag IDs and
# list rows on screen are made-up examples; the panels say SIMPLIFIED where the flow is shortened.
SCENE = KIT + r'''// Episode 60's picture (NETC, simplified): a car with a tag on its windshield, the lane's reader on a gantry,
// banks as small temples, and NPCI's switch in the middle routing to the issuer.
var FT = (function () {
  var el = G.el;
  // a side-on car centred at (cx, cy); g.tag is the small tag on its windshield
  function car(parent, cx, cy, s) {
    s = s || 1;
    var g = el("g", {}, parent);
    el("path", { d: "M" + (cx - 150 * s) + " " + (cy + 30 * s) + "V" + (cy - 10 * s) + "L" + (cx - 90 * s) + " " + (cy - 20 * s) +
      "L" + (cx - 50 * s) + " " + (cy - 70 * s) + "H" + (cx + 60 * s) + "L" + (cx + 110 * s) + " " + (cy - 20 * s) +
      "L" + (cx + 150 * s) + " " + (cy - 10 * s) + "V" + (cy + 30 * s) + "Z", class: "card-fg" }, g);
    el("path", { d: "M" + (cx - 40 * s) + " " + (cy - 58 * s) + "H" + (cx + 52 * s) + "L" + (cx + 90 * s) + " " + (cy - 22 * s) + "H" + (cx - 72 * s) + "Z", class: "ln" }, g);
    [-90, 90].forEach(function (d) { el("circle", { cx: cx + d * s, cy: cy + 30 * s, r: 22 * s, class: "card-fg" }, g); });
    g.tag = el("rect", { x: cx + 58 * s, y: cy - 50 * s, width: 16 * s, height: 16 * s, rx: 3, class: "fg" }, g);
    return g;
  }
  // a bank: triangle roof, three columns, a base; label under it
  function bank(parent, cx, cy, label, lit) {
    var g = el("g", {}, parent), c = lit ? "ln-fg" : "ln";
    el("path", { d: "M" + (cx - 70) + " " + (cy - 30) + "L" + cx + " " + (cy - 75) + "L" + (cx + 70) + " " + (cy - 30) + "Z", class: c }, g);
    [-45, 0, 45].forEach(function (d) { el("path", { d: "M" + (cx + d) + " " + (cy - 20) + "V" + (cy + 40), class: c }, g); });
    el("path", { d: "M" + (cx - 75) + " " + (cy + 50) + "H" + (cx + 75), class: c }, g);
    if (label) g.lab = K.txt(g, cx, cy + 100, label, lit ? "lab-fg mid sm" : "lab mid sm");
    return g;
  }
  // a toll gantry over the lane: two posts and a beam, with a reader box on the beam
  function gantry(parent, x0, x1, y) {
    var g = el("g", {}, parent);
    el("path", { d: "M" + x0 + " " + (y + 260) + "V" + y + "H" + x1 + "V" + (y + 260), class: "ln" }, g);
    g.reader = el("rect", { x: (x0 + x1) / 2 - 34, y: y - 2, width: 68, height: 40, rx: 6, class: "card-fg" }, g);
    return g;
  }
  return { car: car, bank: bank, gantry: gantry };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): no cash, no card, no stopping to pay; how FASTag pays the toll.", body='''
          var gt = FT.gantry(svg, 230, 850, 1020);
          var c = FT.car(svg, 540, 1240, 1.2);
          K.txt(svg, 540, 1000, "TOLL LANE", "lab mid sm");
          var p = G.pill(svg, 540, 1390, "NO CASH · NO CARD", { align: "mid", size: 30, h: 54 });
          K.txt(svg, 540, 1462, "FASTAG · NETC (SIMPLIFIED)", "lab mid");
          K.punch(tl, p, C.cash - 0.05, 1.06);
          K.punch(tl, c.tag, C.fastag - 0.05, 1.6);
''')
FR["02-read"] = dict(note="A passive RFID tag sits on your windshield. The lane's reader picks up its tag ID as you roll in.", body='''
          var gt = FT.gantry(svg, 230, 850, 1010);
          var c = FT.car(svg, 400, 1210, 1.1);
          K.punch(tl, c.tag, C.windshield - 0.05, 1.8);
          K.reveal(tl, K.txt(svg, 470, 1335, "PASSIVE RFID TAG", "lab-fg mid sm"), C.passive - 0.1);
          var waves = el("g", {}, svg);
          [30, 55, 80].forEach(function (r) { el("path", { d: "M" + (540 - r) + " " + (1050 + r * 0.6) + "Q540 " + (1050 + r * 1.3) + " " + (540 + r) + " " + (1050 + r * 0.6), class: "ln-fg" }, waves); });
          K.reveal(tl, waves, C.reader - 0.1);
          tl.fromTo(c, { x: 0 }, { x: 140, duration: 1.4, ease: "power1.out", immediateRender: false }, K.at(C.roll - 0.4));
          K.pop(tl, G.pill(svg, 540, 1420, "TAG ID  34161F…", { align: "mid", size: 28, h: 52 }), C.id - 0.12);
''')
FR["03-check"] = dict(note="The lane checks it against a synced list of blocked and low-balance tags, so a bad tag is caught right there.", body='''
          var list = K.sheet(svg, 200, 1020, 680, [{ t: "EXCEPTION LIST (SYNCED)", c: "lab-fg" }, { t: "29C1…  BLACKLISTED", c: "k-code-d" },
            { t: "7A44…  LOW BALANCE", c: "k-code-d" }], { lh: 54 });
          K.pop(tl, list, C.synced - 0.2);
          K.punch(tl, list.rows[1], C.blocked - 0.05, 1.04);
          K.punch(tl, list.rows[2], C.low - 0.05, 1.04);
          var ok = el("g", {}, svg);
          K.check(ok, 330, 1320, 22);
          K.txt(ok, 370, 1330, "YOUR TAG: NOT LISTED", "lab-fg");
          K.pop(tl, ok, C.bad - 0.4);
          K.pop(tl, G.pill(svg, 540, 1440, "BAD TAG? CAUGHT AT THE LANE", { align: "mid", size: 24, h: 44, outline: true }), C.caught - 0.12);
''')
FR["04-fare"] = dict(note="The plaza sends the read to its bank, the acquirer, which looks up your vehicle class and works out the fare.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          K.server(top, 200, 1060, 90, "PLAZA");
          var acq = FT.bank(top, 540, 1090, "ACQUIRER BANK", true);
          K.pop(tl, acq, C.bank - 0.15);
          var a1 = K.arrow(lines, [270, 1090], [440, 1090]);
          K.drawArrow(tl, a1, C.sends - 0.2, 0.35);
          var m = K.sheet(svg, 680, 1010, 300, [{ t: "MAPPER", c: "lab-fg" }, { t: "CLASS: CAR", c: "k-code" }], { lh: 50 });
          K.pop(tl, m, C.vehicle - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1380, "FARE BY VEHICLE CLASS", { align: "mid", size: 30, h: 54 }), C.fare - 0.12);
''')
FR["05-route"] = dict(note="NPCI's switch then routes the debit to whichever bank issued your tag.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          FT.bank(top, 170, 1170, "ACQUIRER");
          var sw = K.card(top, 500, 1170, 220, 110, "NPCI SWITCH", { lit: true, size: 24 });
          K.pop(tl, sw, C.switch - 0.15);
          K.drawArrow(tl, K.arrow(lines, [250, 1170], [385, 1170]), C.switch - 0.1, 0.3);
          var iss = [1040, 1200, 1360].map(function (y, k) { return FT.bank(top, 800, y - 30, null, k == 1); });
          K.txt(top, 880, 1185, "ISSUER", "lab-fg sm");
          var hit = K.arrow(lines, [615, 1170], [715, 1170]);
          K.drawArrow(tl, hit, C.routes - 0.1, 0.4);
          [0, 2].forEach(function (k) { K.fade(tl, iss[k], C.issued - 0.1, 1, 0.3, 0.4); });
''')
FR["06-debit"] = dict(note="That issuer debits your linked account, texts you, and the answer flows back to the plaza.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          FT.bank(top, 200, 1100, "ISSUER", true);
          var acct = K.card(top, 560, 1080, 280, 110, null, { lit: true });
          K.txt(acct, 560, 1070, "YOUR ACCOUNT", "lab-fg mid sm");
          K.txt(acct, 560, 1110, "− TOLL", "lab mid sm");
          K.pop(tl, acct, C.debits - 0.15);
          var ph = el("g", {}, svg);
          K.phone(ph, 870, 1100, null, 0.8);
          K.envelope(ph, 870, 1090, 50, true);
          K.pop(tl, ph, C.texts - 0.15);
          var back = K.arrow(lines, [800, 1320], [280, 1320]);
          K.drawArrow(tl, back, C.answer - 0.2, 0.5);
          K.reveal(tl, K.txt(svg, 540, 1300, "RESPONSE → BACK TO THE PLAZA", "lab mid sm"), C.answer);
          K.pop(tl, G.pill(svg, 540, 1430, "TOLL PAID", { align: "mid", size: 32, h: 58 }), C.plaza - 0.12);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"cash": "cash", "card": "card", "stopping": "stopping", "pay": "pay",
                                  "fastag": "fastag", "toll": "toll"}, {}),
    ("f02-read", "02-read.html", {"passive": "passive", "rfid": "rfid", "windshield": "windshield",
                                  "reader": "reader", "id": "id", "roll": "roll"}, {}),
    ("f03-check", "03-check.html", {"lane": "lane", "checks": "checks", "synced": "synced", "list": "list",
                                    "blocked": "blocked", "low": "low-balance", "bad": "bad", "caught": "caught"}, {}),
    ("f04-fare", "04-fare.html", {"plaza": "plaza", "sends": "sends", "bank": "bank", "acquirer": "acquirer",
                                  "vehicle": "vehicle", "class": "class", "fare": "fare"}, {}),
    ("f05-route", "05-route.html", {"npci": "npci's", "switch": "switch", "routes": "routes", "debit": "debit",
                                    "issued": "issued"}, {}),
    ("f06-debit", "06-debit.html", {"issuer": "issuer", "debits": "debits", "linked": "linked",
                                    "account": "account", "texts": "texts", "answer": "answer", "plaza": "plaza"}, {}),
    ("f07-recap", "07-recap.html", {"read": "read", "check": "check", "price": "price", "route": "route",
                                    "debit": "debit", "cash": "cash", "paid": "paid"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n61": "sixty-one"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"cash", "card", "stopping", "fastag", "toll"},
    {"passive", "rfid", "windshield", "reader", "id"},
    {"synced", "list", "blocked", "low-balance", "caught"},
    {"acquirer", "vehicle", "class", "fare"},
    {"npci's", "switch", "routes", "debit", "issued"},
    {"issuer", "debits", "account", "texts", "answer"},
    {"read", "check", "price", "route", "debit", "paid"},
    {"save", "follow", "part", "sixty-one"},
]

EPISODE = "60"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["READ", "CHECK", "PRICE", "ROUTE", "DEBIT"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["READ THE TAG", "THE EXCEPTION LIST", "ACQUIRER PRICES IT", "NPCI ROUTES IT", "ISSUER DEBITS"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("read", 0), ("check", 1), ("price", 2), ("route", 3), ("debit", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["READ", "CHECK", "PRICE", "ROUTE", "DEBIT"], ["read", "check", "price", "route", "debit"],
            "NO CASH, NO CARD, TOLL PAID", "paid")
from kit import tighten_recap
tighten_recap(EPS, EP)
write_close(EP, 61, "sixty-one")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep60 templates written")
