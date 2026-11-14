import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd53-otp-sms"

# Generic A2P SMS flow, simplified: app server -> SMS gateway -> carrier's SMSC (SMPP) -> phone. No company named.
SCENE = KIT + r'''// Episode 53's pictures: a cell tower, and an SMS bubble on a phone screen.
var OT = (function () {
  var el = G.el;
  // a cell tower: a mast with two arcs on each side, base at (x, y)
  function tower(parent, x, y, label) {
    var g = el("g", {}, parent);
    el("path", { d: "M" + (x - 40) + " " + y + "L" + x + " " + (y - 150) + "L" + (x + 40) + " " + y + "M" + (x - 24) + " " + (y - 60) + "H" + (x + 24), class: "ln-fg" }, g);
    [28, 50].forEach(function (r) {
      el("path", { d: "M" + (x - r) + " " + (y - 150 - r * 0.6) + "A" + r + " " + r + " 0 0 0 " + (x - r) + " " + (y - 150 + r * 0.6), class: "ln" }, g);
      el("path", { d: "M" + (x + r) + " " + (y - 150 - r * 0.6) + "A" + r + " " + r + " 0 0 1 " + (x + r) + " " + (y - 150 + r * 0.6), class: "ln" }, g);
    });
    if (label) g.lab = K.txt(g, x, y + 46, label, "lab-fg mid");
    return g;
  }
  // a big phone with a code bubble on its screen; g.bub is the bubble
  function phoneCode(parent, x, y, code) {
    var g = el("g", {}, parent);
    el("rect", { x: x - 90, y: y - 150, width: 180, height: 300, rx: 24, class: "card-fg" }, g);
    g.bub = el("g", {}, g);
    el("rect", { x: x - 70, y: y - 70, width: 140, height: 64, rx: 14, class: "pill" }, g.bub);
    K.txt(g.bub, x, y - 26, code, "pill-t mid");
    return g;
  }
  return { tower: tower, phoneCode: phoneCode };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): your OTP never comes straight from the app; two other companies touch it.", body='''
          var app = K.card(svg, 170, 1200, 190, 110, "APP", { lit: true, size: 30 });
          var mid = el("g", {}, svg);
          [["?", 430], ["?", 650]].forEach(function (r) {
            K.card(mid, r[1], 1200, 150, 110, null, { dash: true });
            K.qmark(mid, r[1], 1200, 30);
          });
          var ph = OT.phoneCode(svg, 900, 1200, "482 913");
          var ar = el("g", {}, svg);
          K.arrow(ar, [270, 1200], [350, 1200]);
          K.arrow(ar, [510, 1200], [570, 1200]);
          K.arrow(ar, [730, 1200], [800, 1200]);
          K.txt(svg, 540, 1420, "TWO COMPANIES IN THE MIDDLE", "lab-fg mid");
          K.punch(tl, mid, C.two - 0.05, 1.05);
''')
FR["02-code"] = dict(note="First, the server makes a random code, saves a hash of it, and starts a short timer.", body='''
          var srv = K.server(svg, 220, 1150, 110, "SERVER");
          var code = G.pill(svg, 540, 1110, "482 913", { align: "mid", size: 40, h: 70 });
          K.popIn(tl, code, C.random - 0.1);
          var h = el("g", {}, svg);
          K.card(h, 540, 1260, 380, 76, null, { lit: true });
          K.txt(h, 540, 1272, "SAVED: HASH(CODE)", "k-code mid");
          K.pop(tl, h, C.hash - 0.15);
          var t = el("g", {}, svg);
          el("circle", { cx: 885, cy: 1180, r: 60, class: "ring" }, t);
          K.seg(t, [885, 1180], [885, 1138], "ln-fg");
          K.seg(t, [885, 1180], [915, 1180], "ln-fg");
          K.txt(t, 885, 1290, "SHORT TIMER", "lab-fg mid");
          K.pop(tl, t, C.timer - 0.15);
''')
FR["03-gateway"] = dict(note="It sends the text to an SMS gateway, a company that connects apps to phone networks.", body='''
          var srv = K.server(svg, 180, 1160, 90, "SERVER");
          var a = K.arrow(svg, [270, 1180], [410, 1180]);
          var gw = K.card(svg, 590, 1180, 300, 110, "SMS GATEWAY", { lit: true, size: 30 });
          K.drawArrow(tl, a, C.sends - 0.1);
          K.pop(tl, gw, C.gateway - 0.2);
          var nets = el("g", {}, svg);
          [1090, 1180, 1270].forEach(function (y) { K.arrow(nets, [745, 1180], [820, y], "ln"); });
          K.txt(nets, 840, 1190, "NETWORKS", "lab-fg sm");
          K.pop(tl, nets, C.networks - 0.2);
          K.pop(tl, G.pill(svg, 590, 1400, "A COMPANY YOU NEVER SEE", { align: "mid", size: 26, h: 46, outline: true }), C.company - 0.15);
''')
FR["04-smsc"] = dict(note="The gateway hands it to your carrier's message center, usually over a protocol called SMPP.", body='''
          var gw = K.card(svg, 210, 1180, 260, 100, "GATEWAY", { lit: true, size: 28 });
          var a = K.arrow(svg, [345, 1180], [600, 1180]);
          var sm = K.card(svg, 790, 1180, 340, 120, null, { lit: true });
          K.txt(sm, 790, 1170, "CARRIER'S", "lab mid sm");
          K.txt(sm, 790, 1210, "MESSAGE CENTER", "lab-fg mid");
          K.drawArrow(tl, a, C.hands - 0.1);
          K.pop(tl, sm, C.carrier - 0.2);
          var p = G.pill(svg, 472, 1130, "SMPP", { align: "mid", size: 28, h: 48 });
          K.popIn(tl, p, C.smpp - 0.15);
          K.pop(tl, K.txt(svg, 790, 1300, "(THE SMSC)", "lab mid sm"), C.center + 0.2);
''')
FR["05-deliver"] = dict(note="The message center finds your phone and delivers it. If your phone is off, it holds the text and retries.", body='''
          var sm = K.card(svg, 200, 1150, 260, 100, "SMSC", { lit: true, size: 30 });
          var tw = OT.tower(svg, 520, 1260, "YOUR CELL");
          K.pop(tl, tw, C.finds - 0.2);
          var ph = OT.phoneCode(svg, 850, 1180, "482 913");
          K.pop(tl, ph, C.delivers - 0.2);
          var hold = el("g", {}, svg);
          K.envelope(hold, 200, 1300, 90, true);
          K.txt(hold, 200, 1390, "HELD, RETRIED", "lab-fg mid sm");
          K.pop(tl, hold, C.holds - 0.2);
          K.pop(tl, K.txt(svg, 850, 1400, "PHONE OFF? IT WAITS", "lab mid sm"), C.off - 0.15);
''')
FR["06-check"] = dict(note="You type the code. The server checks the hash and the timer, then deletes it, so it works once.", body='''
          var box = el("g", {}, svg);
          K.card(box, 300, 1100, 380, 90, null, { lit: true });
          K.txt(box, 300, 1114, "482 913", "k-num");
          K.pop(tl, box, C.type - 0.15);
          var rows = el("g", {}, svg);
          [["HASH MATCHES", 1250, "hash"], ["TIMER NOT UP", 1340, "timer"]].forEach(function (r) {
            var g = el("g", {}, rows);
            K.check(g, 160, r[1], 20);
            K.txt(g, 200, r[1] + 10, r[0], "lab-fg");
            K.pop(tl, g, C[r[2]] - 0.15);
          });
          var del = el("g", {}, svg);
          K.card(del, 780, 1290, 280, 90, null, { dash: true });
          K.txt(del, 780, 1302, "HASH(CODE)", "k-code-d mid");
          K.strike(tl, del, 660, 900, 1290, C.deletes - 0.1);
          K.pop(tl, G.pill(svg, 540, 1480, "WORKS ONCE", { align: "mid", size: 30, h: 54 }), C.once - 0.15);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"otp": "otp", "straight": "straight", "app": "app", "two": "two",
                                  "companies": "companies"}, {}),
    ("f02-code", "02-code.html", {"server": "server", "random": "random", "code": "code", "hash": "hash",
                                  "timer": "timer"}, {}),
    ("f03-gateway", "03-gateway.html", {"sends": "sends", "sms": "sms", "gateway": "gateway", "company": "company",
                                        "networks": "networks"}, {}),
    ("f04-smsc", "04-smsc.html", {"gateway": "gateway", "hands": "hands", "carrier": "carrier's",
                                  "center": "center", "protocol": "protocol", "smpp": "smpp"}, {}),
    ("f05-deliver", "05-deliver.html", {"center": "center", "finds": "finds", "phone": "phone",
                                        "delivers": "delivers", "off": "off", "holds": "holds",
                                        "retries": "retries"}, {}),
    ("f06-check", "06-check.html", {"type": "type", "code": "code", "hash": "hash", "timer": "timer",
                                    "deletes": "deletes", "once": "once"}, {}),
    ("f07-recap", "07-recap.html", {"code": "code", "gateway": "gateway", "carrier": "carrier", "phone": "phone",
                                    "check": "check", "never": "never"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n54": "fifty-four"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"otp", "straight", "app", "two", "companies"},
    {"random", "code", "hash", "timer"},
    {"sms", "gateway", "company", "networks"},
    {"carrier's", "message", "center", "smpp"},
    {"finds", "delivers", "off", "holds", "retries"},
    {"code", "hash", "timer", "deletes", "once"},
    {"code", "gateway", "carrier", "phone", "check", "never"},
    {"save", "follow", "part", "fifty-four"},
]

EPISODE = "53"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["CODE", "GATEWAY", "SMSC", "PHONE", "CHECK"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["MAKE THE CODE", "THE SMS GATEWAY", "THE CARRIER", "DELIVERY", "THE CHECK"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("code", 0), ("gateway", 1), ("carrier", 2), ("phone", 3), ("check", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["CODE", "GATEWAY", "CARRIER", "PHONE", "CHECK"], ["code", "gateway", "carrier", "phone", "check"],
            "TWO COMPANIES YOU NEVER SEE", "never")
__import__("kit").tighten_recap(EPS, EP)
write_close(EP, 54, "fifty-four")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep53 templates written")
