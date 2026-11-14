import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd67-aadhaar-otp"

# Facts: UIDAI "Aadhaar OTP Request API 2.5", UIDAI developer section (AES-256 session key under UIDAI's public key),
# UIDAI "Operational Model" (CIDR, digitally signed Yes/No). Simplified; the OTP digits on screen are made up.
SCENE = KIT + r'''// Episode 67's picture: the app as a server cube, UIDAI as a lit card with a database, your phone with an OTP box.
var AO = (function () {
  var el = G.el;
  function uidai(parent, cx, cy, label) {
    var g = K.card(parent, cx, cy, 220, 96, null, { lit: true });
    K.txt(g, cx, cy + 10, label || "UIDAI", "lab-fg mid");
    return g;
  }
  // an OTP box of six cells on a phone screen, centred at (cx, cy); digits optional
  function otp(parent, cx, cy, digits) {
    var g = el("g", {}, parent);
    for (var i = 0; i < 6; i++) {
      var x = cx - 75 + i * 30;
      el("rect", { x: x - 12, y: cy - 18, width: 24, height: 36, rx: 4, class: "card" }, g);
      if (digits) K.txt(g, x, cy + 9, digits[i], "lab-fg mid sm");
    }
    return g;
  }
  return { uidai: uidai, otp: otp };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): the app never checks your Aadhaar OTP. UIDAI checks it, in five steps.", body='''
          var ph = K.phone(svg, 200, 1170, "YOUR OTP", 1.1);
          AO.otp(svg, 200, 1170, "••••••");
          var app = el("g", {}, svg);
          K.server(app, 520, 1130, 80, "THE APP");
          K.cross(app, 590, 1080, 20);
          var u = AO.uidai(svg, 830, 1170, "UIDAI");
          var ok = K.check(svg, 930, 1110, 22);
          var q = G.pill(svg, 540, 1430, "UIDAI CHECKS IT · 5 STEPS", { align: "mid", size: 28, h: 52 });
          K.punch(tl, app, C.never - 0.05, 1.05);
          K.punch(tl, u, C.uidai - 0.05, 1.06);
          K.punch(tl, q, C.five - 0.05, 1.05);
''')
FR["02-request"] = dict(note="One: the app sends your Aadhaar number to UIDAI, through a licensed agency's secure link.", body='''
          var lines = el("g", {}, svg), mv = el("g", {}, svg);
          K.seg(lines, [250, 1170], [410, 1170], "ln");
          K.seg(lines, [630, 1170], [730, 1170], "ln-fg");
          K.server(svg, 180, 1140, 70, "THE APP");
          var asa = K.card(svg, 520, 1170, 220, 96, null, { lit: false });
          K.txt(asa, 520, 1162, "LICENSED", "lab-fg mid sm");
          K.txt(asa, 520, 1194, "AGENCY", "lab-fg mid sm");
          AO.uidai(svg, 850, 1170);
          K.travel(tl, K.packet(mv), [250, 1140], [410, 1140], C.sends - 0.1, 0.5);
          K.travel(tl, K.packet(mv), [630, 1140], [740, 1140], C.uidai - 0.05, 0.4);
          K.pop(tl, G.pill(svg, 330, 1330, "AADHAAR NUMBER", { align: "mid", size: 26, h: 46 }), C.number - 0.15);
          K.pop(tl, K.lock(svg, 680, 1330, 0.6), C.secure - 0.1);
          K.pop(tl, K.txt(svg, 680, 1400, "SECURE LINK", "lab-fg mid sm"), C.link - 0.1);
''')
FR["03-otp"] = dict(note="Two: UIDAI makes a one-time password and sends it to your registered mobile or email.", body='''
          var u = AO.uidai(svg, 270, 1120);
          K.pop(tl, G.pill(svg, 270, 1240, "ONE-TIME PASSWORD", { align: "mid", size: 24, h: 44, outline: true }), C.password - 0.15);
          var a = K.arrow(svg, [400, 1150], [690, 1150]);
          K.drawArrow(tl, a, C.sends - 0.1, 0.4);
          var ph = el("g", {}, svg);
          K.phone(ph, 790, 1180, null, 1.2);
          AO.otp(ph, 790, 1170, "482917");
          K.pop(tl, ph, C.registered - 0.2);
          K.pop(tl, K.txt(svg, 790, 1330, "REGISTERED MOBILE", "lab-fg mid sm"), C.mobile - 0.1);
          K.pop(tl, K.envelope(svg, 790, 1410, 70, true), C.email - 0.1);
          K.pop(tl, K.txt(svg, 540, 1460, "EXAMPLE CODE", "lab mid sm"), C.registered);
''')
FR["04-type"] = dict(note="Three: you type it into the app. Only one OTP is valid at a time, and it expires.", body='''
          var app = K.browser(svg, 360, 1130, 420, 190, null);
          K.txt(svg, 360, 1110, "ENTER OTP", "lab-fg mid sm");
          var d = AO.otp(svg, 360, 1170, "482917");
          K.reveal(tl, d, C.type - 0.1, 0.5);
          K.pop(tl, G.pill(svg, 360, 1330, "ONLY ONE VALID AT A TIME", { align: "mid", size: 24, h: 44, outline: true }), C.only - 0.15);
          var clk = el("g", {}, svg);
          el("circle", { cx: 800, cy: 1150, r: 70, class: "card-fg" }, clk);
          el("path", { d: "M800 1150V1100M800 1150L835 1170", class: "ln-fg" }, clk);
          K.pop(tl, clk, C.expires - 0.2);
          K.pop(tl, K.txt(svg, 800, 1270, "IT EXPIRES", "lab-fg mid"), C.expires - 0.1);
''')
FR["05-encrypt"] = dict(note="Four: the app encrypts it with a fresh key, which is locked with UIDAI's public key.", body='''
          var otp = K.card(svg, 300, 1110, 260, 90, null, { lit: true });
          K.txt(otp, 300, 1121, "OTP 482917", "k-code mid");
          var l1 = el("g", {}, svg);
          K.lock(l1, 300, 1240, 1);
          K.key(l1, 300, 1330, 1.1);
          K.txt(l1, 300, 1400, "FRESH KEY", "lab-fg mid sm");
          K.pop(tl, l1, C.fresh - 0.15);
          K.fade(tl, otp, C.encrypts, 1, 0.4, 0.4);
          var l2 = el("g", {}, svg);
          K.lock(l2, 760, 1240, 1);
          K.key(l2, 760, 1330, 1.1);
          K.txt(l2, 760, 1400, "UIDAI PUBLIC KEY", "lab-fg mid sm");
          var a = K.arrow(svg, [380, 1330], [660, 1330], "ln");
          K.drawArrow(tl, a, C.locked - 0.15, 0.4);
          K.pop(tl, l2, C.public - 0.15);
''')
FR["06-answer"] = dict(note="Five: UIDAI's central database checks it and sends back a digitally signed yes or no.", body='''
          var db = K.db(svg, 260, 1080, 100, 110, "CENTRAL DATABASE", true);
          K.pop(tl, db, C.central - 0.15);
          var ok = K.check(svg, 260, 1320, 24);
          K.popIn(tl, ok, C.checks - 0.05);
          var a = K.arrow(svg, [420, 1160], [600, 1160]);
          K.drawArrow(tl, a, C.sends - 0.1, 0.4);
          var ans = el("g", {}, svg);
          K.card(ans, 790, 1160, 340, 150, null, { lit: true });
          K.txt(ans, 790, 1150, "YES / NO", "k-num");
          K.txt(ans, 790, 1205, "DIGITALLY SIGNED", "lab mid sm");
          K.pop(tl, ans, C.signed - 0.2);
          K.pop(tl, K.txt(svg, 790, 1290, "BACK TO THE APP", "lab-fg mid sm"), C.yes - 0.1);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"app": "app", "never": "never", "checks": "checks", "aadhaar": "aadhaar",
                                  "otp": "otp", "uidai": "uidai", "five": "five", "steps": "steps"}, {}),
    ("f02-request", "02-request.html", {"app": "app", "sends": "sends", "aadhaar": "aadhaar", "number": "number",
                                        "uidai": "uidai", "licensed": "licensed", "secure": "secure",
                                        "link": "link"}, {}),
    ("f03-otp", "03-otp.html", {"uidai": "uidai", "makes": "makes", "password": "password", "sends": "sends",
                                "registered": "registered", "mobile": "mobile", "email": "email"}, {}),
    ("f04-type", "04-type.html", {"type": "type", "app": "app", "only": "only", "otp": "otp", "valid": "valid",
                                  "expires": "expires"}, {}),
    ("f05-encrypt", "05-encrypt.html", {"app": "app", "encrypts": "encrypts", "fresh": "fresh", "key": "key",
                                        "locked": "locked", "public": "public", "key2": "key"}, {}),
    ("f06-answer", "06-answer.html", {"central": "central", "database": "database", "checks": "checks",
                                      "sends": "sends", "signed": "signed", "yes": "yes", "no": "no"}, {}),
    ("f07-recap", "07-recap.html", {"number": "number", "code": "code", "encrypted": "encrypted",
                                    "signed": "signed", "passes": "passes"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n68": "sixty-eight"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"app", "never", "checks", "aadhaar", "otp", "uidai", "five"},
    {"aadhaar", "number", "uidai", "licensed", "agency's", "secure", "link"},
    {"one-time", "password", "registered", "mobile", "email"},
    {"type", "only", "one", "valid", "expires"},
    {"encrypts", "fresh", "key", "locked", "public"},
    {"central", "database", "checks", "signed", "yes", "no"},
    {"number", "code", "encrypted", "signed", "answer", "passes"},
    {"save", "follow", "part", "sixty-eight"},
]

EPISODE = "67"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["ASK", "OTP", "TYPE", "LOCK", "VERIFY"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["NUMBER TO UIDAI", "OTP TO YOUR PHONE", "YOU TYPE IT", "ENCRYPT IT", "SIGNED YES OR NO"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("number", 0), ("code", 1), ("encrypted", 3), ("signed", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["NUMBER IN", "CODE TO YOUR PHONE", "ENCRYPTED CHECK", "SIGNED ANSWER"],
            ["number", "code", "encrypted", "signed"], "THE APP JUST PASSES IT ON", "passes")
write_close(EP, 68, "sixty-eight")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep67 templates written")
