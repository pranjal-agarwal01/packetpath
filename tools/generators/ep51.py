import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd51-sessions-jwt"

# Facts: OWASP Session Management and JWT cheat sheets, RFC 7519 (claims sub/exp), RFC 7515 (signatures).
# The ID and claim values on screen are examples.
SCENE = KIT + r'''// Episode 51's picture: a session is a store row on the server; a JWT is a three-part token (header.payload.signature).
var JW = (function () {
  var el = G.el;
  // a token bar of three segments centred at (cx, cy); g.seg[0..2]
  function token(parent, cx, cy, w, lit) {
    var g = el("g", {}, parent), h = 64, x0 = cx - w / 2, parts = [0.28, 0.44, 0.28], x = x0;
    g.seg = parts.map(function (p, i) {
      var s = el("rect", { x: x + (i ? 6 : 0), y: cy - h / 2, width: w * p - (i ? 6 : 0), height: h, rx: 8, class: lit ? "card-fg" : "card" }, g);
      x += w * p;
      return s;
    });
    return g;
  }
  return { token: token };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): sessions or JWTs? Pick wrong, and your stolen token works until it expires.", body='''
          var a = K.card(svg, 320, 1170, 340, 280, null, { lit: true });
          K.txt(a, 320, 1080, "SESSION", "lab-fg mid");
          K.db(a, 320, 1140, 70, 80, null, false);
          var b = K.card(svg, 760, 1170, 340, 280, null, { lit: true });
          K.txt(b, 760, 1080, "JWT", "lab-fg mid");
          JW.token(b, 760, 1190, 260, false);
          var q = G.pill(svg, 540, 1420, "STOLEN? WORKS UNTIL IT EXPIRES", { align: "mid", size: 26, h: 50 });
          K.punch(tl, a, C.sessions - 0.05, 1.05);
          K.punch(tl, b, C.jwts - 0.05, 1.05);
          K.punch(tl, q, C.stolen - 0.05, 1.05);
''')
FR["02-session"] = dict(note="With a session, the server keeps your login. Your cookie holds only a random ID.", body='''
          var srv = K.server(svg, 780, 1090, 80, null);
          var st = K.db(svg, 780, 1220, 90, 90, "SESSION STORE", true);
          K.pop(tl, st, C.keeps - 0.15);
          K.browser(svg, 270, 1180, 230, 160, "YOUR BROWSER");
          var ck = G.pill(svg, 270, 1200, "ID 7f3a9c", { align: "mid", size: 26, h: 46, outline: true });
          K.pop(tl, ck, C.cookie - 0.15);
          K.pop(tl, K.txt(svg, 270, 1420, "ONLY A RANDOM ID", "lab mid"), C.random - 0.1);
''')
FR["03-lookup"] = dict(note="On every request, the server looks that ID up. Delete it, and you're logged out instantly.", body='''
          var lines = el("g", {}, svg), mv = el("g", {}, svg);
          K.seg(lines, [300, 1090], [700, 1090], "ln");
          K.browser(svg, 210, 1090, 170, 120, null);
          K.server(svg, 820, 1060, 80, null);
          K.travel(tl, K.packet(mv), [310, 1060], [700, 1060], C.request - 0.2, 0.5);
          var st = K.sheet(svg, 190, 1200, 700, [{ t: "ID 7f3a9c  →  user 4821", c: "k-code" }], { lh: 52 });
          K.fade(tl, st, C.looks - 0.1, 0.35, 1, 0.3);
          K.strike(tl, svg, 215, 860, 1240, C.delete - 0.05);
          K.popIn(tl, G.pill(svg, 540, 1400, "LOGGED OUT, INSTANTLY", { align: "mid", size: 28, h: 50 }), C.logged - 0.1);
''')
FR["04-jwt"] = dict(note="A JWT carries the data itself: your user ID and an expiry time, signed by the server.", body='''
          var t = JW.token(svg, 540, 1070, 700, true);
          var labs = el("g", {}, svg);
          [[260, "HEADER"], [540, "DATA"], [820, "SIGNATURE"]].forEach(function (r) { K.txt(labs, r[0], 1078, r[1], "lab-fg mid", 19); });
          var data = K.sheet(svg, 280, 1170, 520, [{ t: "sub: user 4821", c: "k-code" }, { t: "exp: in 15 min", c: "k-code" }], { lh: 54 });
          K.pop(tl, data, C.user - 0.15);
          K.reveal(tl, data.rows[1], C.expiry - 0.1);
          var sg = el("g", {}, svg);
          K.key(sg, 380, 1400, 1);
          K.txt(sg, 450, 1410, "SIGNED BY THE SERVER", "lab-fg");
          K.pop(tl, sg, C.signed - 0.15);
''')
FR["05-verify"] = dict(note="The server just checks the signature. No lookup, so any server with the key can verify it.", body='''
          var sv = [250, 540, 830].map(function (x) { return K.server(svg, x, 1080, 70, null); });
          var ok = [250, 540, 830].map(function (x) { return K.check(svg, x, 1220, 22); });
          K.popIn(tl, ok[1], C.checks - 0.1);
          var no = el("g", {}, svg);
          K.db(no, 330, 1330, 50, 50, null, false);
          K.cross(no, 390, 1320, 20);
          K.txt(no, 440, 1370, "NO LOOKUP", "lab-fg");
          K.pop(tl, no, C.lookup - 0.15);
          K.popIn(tl, ok[0], C.any - 0.05);
          K.popIn(tl, ok[2], C.any + 0.1);
          K.pop(tl, G.pill(svg, 540, 1460, "ANY SERVER WITH THE KEY", { align: "mid", size: 26, h: 46, outline: true }), C.key - 0.1);
''')
FR["06-expiry"] = dict(note="But it stays valid until it expires, so keep it short. And it's signed, not encrypted.", body='''
          var ax = el("g", {}, svg);
          el("path", { d: "M180 1110H900", class: "bar-t" }, ax);
          var valid = el("path", { d: "M180 1110H720", class: "bar-f" }, svg);
          G.draw(tl, valid, K.at(C.valid - 0.2), 0.9);
          K.txt(svg, 180, 1070, "ISSUED", "lab");
          K.txt(svg, 720, 1070, "EXPIRES", "lab-fg mid");
          K.pop(tl, G.pill(svg, 540, 1200, "KEEP IT SHORT", { align: "mid", size: 28, h: 50 }), C.short - 0.15);
          var rd = K.sheet(svg, 230, 1290, 620, [{ t: "sub: user 4821   ← READABLE", c: "k-code" }], { lh: 52 });
          K.pop(tl, rd, C.signed - 0.15);
          K.pop(tl, K.txt(svg, 540, 1460, "SIGNED, NOT ENCRYPTED", "lab-fg mid"), C.encrypted - 0.15);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"sessions": "sessions", "jwts": "jwts", "pick": "pick", "wrong": "wrong",
                                  "stolen": "stolen", "token": "token", "works": "works", "expires": "expires"}, {}),
    ("f02-session", "02-session.html", {"session": "session", "server": "server", "keeps": "keeps",
                                        "login": "login", "cookie": "cookie", "holds": "holds", "only": "only",
                                        "random": "random", "id": "id"}, {}),
    ("f03-lookup", "03-lookup.html", {"every": "every", "request": "request", "server": "server",
                                      "looks": "looks", "delete": "delete", "logged": "logged",
                                      "instantly": "instantly"}, {}),
    ("f04-jwt", "04-jwt.html", {"jwt": "jwt", "carries": "carries", "data": "data", "user": "user",
                                "expiry": "expiry", "signed": "signed", "server": "server"}, {}),
    ("f05-verify", "05-verify.html", {"server": "server", "checks": "checks", "signature": "signature",
                                      "lookup": "lookup", "any": "any", "key": "key", "verify": "verify"}, {}),
    ("f06-expiry", "06-expiry.html", {"valid": "valid", "expires": "expires", "short": "short",
                                      "signed": "signed", "encrypted": "encrypted"}, {}),
    ("f07-recap", "07-recap.html", {"sessions": "sessions", "revoke": "revoke", "jwt": "jwt",
                                    "lookup": "lookup", "need": "need"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n52": "fifty-two"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"sessions", "jwts", "wrong", "stolen", "token", "expires"},
    {"session", "server", "keeps", "login", "only", "random", "id"},
    {"every", "request", "looks", "delete", "logged", "instantly"},
    {"jwt", "data", "itself", "user", "expiry", "signed"},
    {"checks", "signature", "lookup", "any", "key", "verify"},
    {"valid", "expires", "short", "signed", "encrypted"},
    {"sessions", "revoke", "jwt", "skips", "lookup", "need"},
    {"save", "follow", "part", "fifty-two"},
]

EPISODE = "51"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["STORE", "LOOKUP", "TOKEN", "VERIFY", "EXPIRY"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["THE SESSION", "LOOKUP + LOGOUT", "THE JWT", "SIGNATURE CHECK", "UNTIL IT EXPIRES"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("revoke", 1), ("lookup", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["SESSIONS: EASY TO REVOKE", "JWTS: NO LOOKUP"], ["revoke", "lookup"], "PICK WHAT YOU NEED", "need")
write_close(EP, 52, "fifty-two")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep51 templates written")
