import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd73-forgot-password"

# Facts follow the OWASP Forgot Password Cheat Sheet: the same reply for existing and missing accounts, a long random
# single-use token that expires, sent as a link by email, and an email to the user after the reset. No expiry time
# is named on screen (OWASP says "an appropriate period").
SCENE = KIT + r'''// Episode 73's pictures: a sign-in card with its "Forgot password?" link, the email, and the reset token.
var FP = (function () {
  var el = G.el;
  // a sign-in card centred on (cx, cy): two empty fields and the forgot link under them
  function signin(parent, cx, cy) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - 230, y: cy - 130, width: 460, height: 260, rx: 16, class: "card-fg" }, g);
    el("rect", { x: cx - 190, y: cy - 92, width: 380, height: 52, rx: 8, class: "card" }, g);
    el("rect", { x: cx - 190, y: cy - 22, width: 380, height: 52, rx: 8, class: "card" }, g);
    K.txt(g, cx - 170, cy - 58, "EMAIL", "lab sm");
    K.txt(g, cx - 170, cy + 12, "PASSWORD", "lab sm");
    g.link = K.txt(g, cx, cy + 90, "FORGOT PASSWORD?", "lab-fg mid");
    el("path", { d: "M" + (cx - 135) + " " + (cy + 100) + "H" + (cx + 135), class: "ln-fg" }, g);
    return g;
  }
  // the token as a line of monospace characters in a lit card
  var TOKEN = "9fK2xQv7Lp0aZr4mT8wYcN1bHs6dE3uJ";
  function token(parent, cx, cy) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - 360, y: cy - 46, width: 720, height: 92, rx: 14, class: "card-fg" }, g);
    K.txt(g, cx, cy + 11, TOKEN, "k-code mid");
    return g;
  }
  return { signin: signin, token: token, TOKEN: TOKEN };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): you click Forgot password, a link lands in your inbox; five rules keep it safe.", body='''
          var card = FP.signin(svg, 360, 1110);
          var mail = el("g", {}, svg);
          K.envelope(mail, 850, 1110, 170, true);
          K.txt(mail, 850, 1210, "RESET LINK", "lab-fg mid sm");
          var ar = K.arrow(svg, [600, 1110], [745, 1110], "ln");
          var p = G.pill(svg, 540, 1380, "FIVE RULES KEEP IT SAFE", { align: "mid", size: 30, h: 54 });
          K.punch(tl, card, C.forgot - 0.05, 1.04);
          K.punch(tl, mail, C.inbox - 0.05, 1.08);
          K.punch(tl, p, C.five - 0.05, 1.06);
''')
FR["02-same"] = dict(note="First, the site gives the same reply whether or not your account exists.", body='''
          var asks = el("g", {}, svg);
          K.card(asks, 270, 1060, 380, 84, "ACCOUNT EXISTS", { lit: true, size: 24 });
          K.card(asks, 270, 1250, 380, 84, "NO ACCOUNT", { lit: true, size: 24 });
          K.pop(tl, asks, C.site - 0.15);
          var reply = el("g", {}, svg);
          K.arrow(reply, [470, 1070], [640, 1140], "ln");
          K.arrow(reply, [470, 1240], [640, 1170], "ln");
          el("rect", { x: 660, y: 1095, width: 330, height: 120, rx: 14, class: "card-fg" }, reply);
          K.txt(reply, 825, 1145, "CHECK YOUR", "lab-fg mid sm");
          K.txt(reply, 825, 1185, "EMAIL", "lab-fg mid sm");
          K.pop(tl, reply, C.same - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1420, "SAME REPLY EITHER WAY", { align: "mid", size: 30, h: 54 }), C.exists - 0.12);
''')
FR["03-token"] = dict(note="It creates a long random token that nobody can guess.", body='''
          var t = FP.token(svg, 540, 1110);
          K.pop(tl, t, C.creates - 0.1);
          var tags = el("g", {}, svg);
          K.txt(tags, 330, 1220, "LONG", "lab-fg mid");
          K.txt(tags, 750, 1220, "RANDOM", "lab-fg mid");
          K.pop(tl, tags, C.long - 0.1);
          K.popIn(tl, G.pill(svg, 540, 1400, "NOBODY CAN GUESS IT", { align: "mid", size: 30, h: 54 }), C.nobody - 0.12);
''')
FR["04-link"] = dict(note="It emails you a link that carries that token.", body='''
          var mail = el("g", {}, svg);
          K.envelope(mail, 540, 1060, 180, true);
          K.pop(tl, mail, C.emails - 0.15);
          var link = el("g", {}, svg);
          el("rect", { x: 110, y: 1196, width: 860, height: 92, rx: 14, class: "card-fg" }, link);
          K.txt(link, 140, 1253, "site.com/reset?token=9fK2xQv7…", "k-code");
          K.pop(tl, link, C.link - 0.15);
          var u = el("path", { d: "M541 1268H937", class: "k-strike" }, svg);
          G.draw(tl, u, K.at(C.carries - 0.05), 0.35);
          K.reveal(tl, K.txt(svg, 740, 1340, "THE TOKEN", "lab-fg mid"), C.token - 0.1);
''')
FR["05-once"] = dict(note="The token works once, and expires after a short time.", body='''
          var r1 = el("g", {}, svg);
          el("rect", { x: 160, y: 1012, width: 760, height: 96, rx: 14, class: "card-fg" }, r1);
          K.txt(r1, 200, 1070, "1ST USE", "lab-fg");
          K.check(r1, 860, 1060, 22);
          K.pop(tl, r1, C.works - 0.15);
          var r2 = el("g", {}, svg);
          el("rect", { x: 160, y: 1142, width: 760, height: 96, rx: 14, class: "card" }, r2);
          K.txt(r2, 200, 1200, "2ND USE", "lab");
          K.cross(r2, 860, 1190, 22);
          K.pop(tl, r2, C.once - 0.12);
          var ex = el("g", {}, svg);
          K.txt(ex, 160, 1330, "EXPIRES", "lab-fg");
          var m = K.meter(ex, 420, 1320, 500, 1);
          K.pop(tl, ex, C.expires - 0.15);
          tl.fromTo(m.fill, { attr: { d: "M420 1320H920" } }, { attr: { d: "M420 1320H426" }, duration: 1.4, ease: "power1.in", immediateRender: false }, K.at(C.short - 0.1));
''')
FR["06-notify"] = dict(note="After the reset, it emails you that your password changed.", body='''
          var done = el("g", {}, svg);
          K.lock(done, 220, 1110, 1.3);
          K.txt(done, 220, 1210, "NEW PASSWORD", "lab-fg mid sm");
          K.pop(tl, done, C.reset - 0.15);
          var ar = K.arrow(svg, [340, 1100], [480, 1100], "ln");
          K.drawArrow(tl, ar, C.emails - 0.2, 0.3);
          var mail = el("g", {}, svg);
          K.envelope(mail, 600, 1100, 150, true);
          el("rect", { x: 700, y: 1050, width: 280, height: 100, rx: 14, class: "card-fg" }, mail);
          K.txt(mail, 840, 1092, "PASSWORD", "lab-fg mid sm");
          K.txt(mail, 840, 1128, "CHANGED", "lab-fg mid sm");
          K.pop(tl, mail, C.emails - 0.05);
          K.popIn(tl, G.pill(svg, 540, 1380, "NOT YOU? NOW YOU KNOW", { align: "mid", size: 28, h: 52, outline: true }), C.changed - 0.1);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"click": "click", "forgot": "forgot", "password": "password", "link": "link",
                                  "inbox": "inbox", "five": "five", "safe": "safe"}, {}),
    ("f02-same", "02-same.html", {"site": "site", "same": "same", "reply": "reply", "account": "account",
                                  "exists": "exists"}, {}),
    ("f03-token", "03-token.html", {"creates": "creates", "long": "long", "random": "random", "token": "token",
                                    "nobody": "nobody", "guess": "guess"}, {}),
    ("f04-link", "04-link.html", {"emails": "emails", "link": "link", "carries": "carries", "token": "token"}, {}),
    ("f05-once", "05-once.html", {"token": "token", "works": "works", "once": "once", "expires": "expires",
                                  "short": "short", "time": "time"}, {}),
    ("f06-notify", "06-notify.html", {"reset": "reset", "emails": "emails", "password": "password",
                                      "changed": "changed"}, {}),
    ("f07-recap", "07-recap.html", {"same": "same", "random": "random", "use": "use", "safe": "safe"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "this", "follow": "follow",
                                    "n74": "seventy-four"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"forgot", "password", "link", "inbox", "five", "safe"},
    {"same", "reply", "account", "exists"},
    {"long", "random", "token", "nobody", "guess"},
    {"emails", "link", "token"},
    {"once", "expires", "short"},
    {"reset", "emails", "password", "changed"},
    {"same", "reply", "random", "token", "one", "use", "safe"},
    {"save", "follow", "part", "seventy-four"},
]

EPISODE = "73"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["SAME", "TOKEN", "LINK", "ONCE", "NOTIFY"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["SAME REPLY EITHER WAY", "A LONG RANDOM TOKEN", "A LINK BY EMAIL", "ONE USE, SHORT LIFE", "TELL THE USER"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("same", 0), ("random", 1), ("use", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["SAME REPLY", "RANDOM TOKEN", "ONE USE"], ["same", "random", "use"], "A SAFE RESET", "safe")
write_close(EP, 74, "seventy-four")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep73 templates written")
