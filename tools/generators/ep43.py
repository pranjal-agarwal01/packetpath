import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd43-cookies-sessions"

# Facts: RFC 9110 (stateless), RFC 6265 (Set-Cookie / Cookie), OWASP Session Management (server-side sessions).
# The session ID and user number on screen are made up and labelled as an example.
SCENE = KIT + r'''// Episode 43's picture: the cookie is a round biscuit with chips; the session store is a card of id -> user rows.
var CK = (function () {
  var el = G.el;
  function cookie(parent, cx, cy, r, label) {
    var g = el("g", {}, parent);
    el("circle", { cx: cx, cy: cy, r: r, class: "ck-body" }, g);
    [[-0.38, -0.3], [0.3, -0.42], [0.05, 0.05], [-0.32, 0.36], [0.42, 0.28]].forEach(function (p) {
      el("circle", { cx: cx + p[0] * r, cy: cy + p[1] * r, r: Math.max(3, r * 0.1), class: "fg" }, g);
    });
    if (label) g.lab = K.txt(g, cx, cy + r + 44, label, "lab-fg mid");
    return g;
  }
  function header(parent, cx, cy, text, w) {
    var g = K.card(parent, cx, cy, w || 520, 70, null, { lit: true });
    K.txt(g, cx, cy + 11, text, "k-code mid");
    return g;
  }
  return { cookie: cookie, header: header };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): without one cookie, you'd log in on every single page.", body='''
          var ck = CK.cookie(svg, 230, 1150, 70, "ONE COOKIE");
          var x = K.cross(svg, 290, 1095, 22);
          var pages = el("g", {}, svg);
          [460, 590, 720, 850].forEach(function (px) {
            K.page(pages, px, 1150, { w: 100, h: 130 });
            K.lock(pages, px, 1232, 0.5);
          });
          var q = G.pill(svg, 540, 1400, "LOG IN ON EVERY PAGE?", { align: "mid", size: 30, h: 54 });
          K.punch(tl, ck, C.cookie - 0.05, 1.08);
          K.punch(tl, pages, C.every - 0.05, 1.04);
          K.punch(tl, q, C.sessions - 0.05, 1.05);
''')
FR["02-stateless"] = dict(note="HTTP is stateless. Each request arrives alone, with no memory of the last one.", body='''
          var lines = el("g", {}, svg), mv = el("g", {}, svg);
          K.seg(lines, [300, 1180], [760, 1180], "ln");
          K.laptop(svg, 200, 1170, "YOU", 0.8);
          var srv = K.server(svg, 870, 1150, 90, "SERVER");
          K.pop(tl, G.pill(svg, 540, 1050, "HTTP IS STATELESS", { align: "mid", size: 30, h: 54 }), C.stateless - 0.15);
          [C.each, C.request, C.alone].forEach(function (t) { K.travel(tl, K.packet(mv), [310, 1150], [760, 1150], t - 0.1, 0.55); });
          K.pop(tl, G.pill(svg, 540, 1420, "NO MEMORY OF THE LAST ONE", { align: "mid", size: 26, h: 46, outline: true }), C.memory - 0.15);
''')
FR["03-session"] = dict(note="When you log in, the server creates a session: a random ID, with your account stored next to it.", body='''
          var lines = el("g", {}, svg);
          K.laptop(svg, 200, 1100, "LOG IN", 0.7);
          var a = K.arrow(svg, [290, 1100], [700, 1100]);
          var srv = K.server(svg, 820, 1080, 80, null);
          K.drawArrow(tl, a, C.log - 0.1, 0.4);
          K.light(tl, srv, C.creates - 0.1);
          var st = K.sheet(svg, 190, 1230, 700, [{ t: "SESSIONS · ON THE SERVER", c: "lab-fg" },
            { t: "ID 7f3a9c2e  →  user 4821", c: "k-code" }], { lh: 56 });
          K.pop(tl, st, C.session - 0.15);
          K.reveal(tl, st.rows[1], C.random - 0.1);
          K.pop(tl, K.txt(svg, 540, 1440, "EXAMPLE VALUES", "lab mid sm"), C.account - 0.1);
''')
FR["04-setcookie"] = dict(note="It sends that ID back in a Set-Cookie header, and your browser saves it.", body='''
          var b = K.browser(svg, 230, 1300, 240, 170, "YOUR BROWSER");
          K.server(svg, 850, 1060, 80, null);
          var h = CK.header(svg, 490, 1130, "Set-Cookie: sid=7f3a9c2e", 520);
          K.pop(tl, h, C.sends - 0.15);
          K.punch(tl, h, C.header - 0.05, 1.05);
          var a = K.arrow(svg, [400, 1175], [300, 1205]);
          K.drawArrow(tl, a, C.browser - 0.3, 0.3);
          var ck = CK.cookie(svg, 230, 1310, 46, null);
          K.popIn(tl, ck, C.browser);
          K.pop(tl, G.pill(svg, 690, 1310, "SAVED", { align: "mid", size: 30, h: 54 }), C.saves - 0.1);
''')
FR["05-sendback"] = dict(note="On every later request to that site, the browser sends the cookie back automatically.", body='''
          var lines = el("g", {}, svg), mv = el("g", {}, svg);
          K.seg(lines, [330, 1170], [760, 1170], "ln");
          K.browser(svg, 220, 1170, 200, 150, null);
          CK.cookie(svg, 220, 1185, 34, null);
          K.server(svg, 870, 1140, 90, "SITE");
          [C.every, C.request, C.sends].forEach(function (t) { K.travel(tl, K.packet(mv), [340, 1140], [760, 1140], t - 0.1, 0.55); });
          K.pop(tl, CK.header(svg, 540, 1330, "Cookie: sid=7f3a9c2e", 520), C.cookie - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1440, "AUTOMATICALLY", { align: "mid", size: 28, h: 50 }), C.automatically - 0.1);
''')
FR["06-lookup"] = dict(note="The server looks up the ID and finds you. Log out, and it deletes the session.", body='''
          var st = K.sheet(svg, 190, 1040, 700, [{ t: "SESSIONS · ON THE SERVER", c: "lab-fg" },
            { t: "ID 7f3a9c2e  →  user 4821", c: "k-code" }], { lh: 56 });
          var hit = el("rect", { x: 205, y: 1114, width: 670, height: 48, rx: 8, class: "ck-hit", opacity: 0 }, svg);
          K.fade(tl, hit, C.looks - 0.05, 0, 1, 0.3);
          var ok = el("g", {}, svg);
          K.check(ok, 330, 1260, 22);
          K.txt(ok, 370, 1270, "FOUND YOU: USER 4821", "lab-fg");
          K.pop(tl, ok, C.finds - 0.15);
          K.pop(tl, G.pill(svg, 540, 1380, "LOG OUT", { align: "mid", size: 28, h: 50, outline: true }), C.log - 0.1);
          K.strike(tl, svg, 220, 860, 1138, C.deletes - 0.05);
          K.fade(tl, ok, C.deletes, 1, 0.25, 0.3);
''')

CSS = '''
.ck-body { fill: #0b0b0b; stroke: #f2f2f0; stroke-width: 3.2; }
.ck-hit { fill: none; stroke: #f2f2f0; stroke-width: 3; stroke-dasharray: 8 7; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"without": "without", "one": "one", "cookie": "cookie", "log": "log",
                                  "every": "every", "single": "single", "page": "page", "sessions": "sessions"}, {}),
    ("f02-stateless", "02-stateless.html", {"http": "http", "stateless": "stateless", "each": "each",
                                            "request": "request", "alone": "alone", "memory": "memory"}, {}),
    ("f03-session", "03-session.html", {"log": "log", "server": "server", "creates": "creates",
                                        "session": "session", "random": "random", "account": "account"}, {}),
    ("f04-setcookie", "04-setcookie.html", {"sends": "sends", "id": "id", "header": "header",
                                            "browser": "browser", "saves": "saves"}, {}),
    ("f05-sendback", "05-sendback.html", {"every": "every", "request": "request", "site": "site",
                                          "sends": "sends", "cookie": "cookie",
                                          "automatically": "automatically"}, {}),
    ("f06-lookup", "06-lookup.html", {"server": "server", "looks": "looks", "finds": "finds", "log": "log",
                                      "deletes": "deletes", "session": "session"}, {}),
    ("f07-recap", "07-recap.html", {"stateless": "stateless", "cookie": "cookie", "lookup": "lookup",
                                    "remembers": "remembers"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n44": "forty-four"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"cookie", "log", "every", "single", "page", "sessions"},
    {"http", "stateless", "alone", "memory"},
    {"log", "session", "random", "id", "account"},
    {"id", "set-cookie", "header", "browser", "saves"},
    {"every", "request", "cookie", "automatically"},
    {"looks", "id", "finds", "log", "deletes", "session"},
    {"stateless", "cookie", "session", "lookup", "remembers"},
    {"save", "follow", "part", "forty-four"},
]

EPISODE = "43"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["STATE", "LOGIN", "COOKIE", "SEND", "LOOKUP"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["STATELESS HTTP", "A NEW SESSION", "SET-COOKIE", "SENT EVERY TIME", "LOOK IT UP"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("stateless", 0), ("cookie", 2), ("lookup", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["STATELESS REQUESTS", "ONE COOKIE", "ONE SESSION LOOKUP"], ["stateless", "cookie", "lookup"],
            "HOW A SITE REMEMBERS YOU", "remembers")
write_close(EP, 44, "forty-four")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS + CSS)
print("ep43 templates written")
