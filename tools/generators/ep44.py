import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd44-authn-authz"

# Facts: RFC 9110 (401 = no valid authentication credentials, 403 = understood but refused) and the OWASP
# Authorization Cheat Sheet (check permissions on every request). Request paths on screen are made-up examples.
SCENE = KIT + r'''// Episode 44's picture: a person, the server that checks them, and a badge (session or token) that says who they are.
var AU = (function () {
  var el = G.el;
  // a badge: a small card with a line for the name, the session or token the server hands back
  function badge(parent, cx, cy, label) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - 190, y: cy - 46, width: 380, height: 92, rx: 12, class: "card-fg" }, g);
    el("circle", { cx: cx - 136, cy: cy, r: 20, class: "usr-h" }, g);
    K.txt(g, cx + 34, cy - 4, label, "lab-fg mid sm");
    K.txt(g, cx + 34, cy + 28, "IT IS YOU", "lab mid sm");
    return g;
  }
  // one request row: method and path in mono, a check slot at the right
  function req(parent, y, text) {
    var g = el("g", {}, parent);
    el("rect", { x: 200, y: y - 36, width: 680, height: 72, rx: 12, class: "card" }, g);
    K.txt(g, 230, y + 11, text, "k-code-d");
    return g;
  }
  return { badge: badge, req: req };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): logged in doesn't mean allowed; two checks.", body='''
          var a = K.card(svg, 290, 1150, 440, 170, null, { lit: true });
          K.txt(a, 290, 1140, "AUTHENTICATION", "lab-fg mid");
          K.txt(a, 290, 1190, "WHO ARE YOU?", "lab mid sm");
          var b = K.card(svg, 790, 1150, 440, 170, null, { lit: true });
          K.txt(b, 790, 1140, "AUTHORIZATION", "lab-fg mid");
          K.txt(b, 790, 1190, "WHAT CAN YOU DO?", "lab mid sm");
          var p = G.pill(svg, 540, 1340, "LOGGED IN ≠ ALLOWED", { align: "mid", size: 32, h: 58 });
          K.txt(svg, 540, 1440, "TWO CHECKS, NOT ONE", "lab mid");
          K.punch(tl, p, C.allowed - 0.05, 1.06);
          K.punch(tl, a, C.authentication - 0.05, 1.05);
          K.punch(tl, b, C.authorization - 0.05, 1.05);
''')
FR["02-who"] = dict(note="Authentication asks one thing: who are you? You prove it with a password, a code, or a passkey.", body='''
          K.person(svg, 540, 1110, 1.1);
          var q = G.pill(svg, 540, 1240, "WHO ARE YOU?", { align: "mid", size: 30, h: 54 });
          K.pop(tl, q, C.who - 0.15);
          [[C.password, 270, "PASSWORD"], [C.code, 540, "CODE"], [C.passkey, 810, "PASSKEY"]].forEach(function (r) {
            var g = el("g", {}, svg);
            K.card(g, r[1], 1380, 230, 76, r[2], { lit: true, size: 26 });
            K.pop(tl, g, r[0] - 0.12);
          });
''')
FR["03-token"] = dict(note="The server checks that proof, then gives you a session or a token that says it's you.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), mv = el("g", {}, svg);
          K.person(top, 220, 1130, 0.9);
          var srv = K.server(top, 830, 1110, 110, "SERVER");
          var go = K.arrow(lines, [300, 1110], [730, 1110]);
          K.drawArrow(tl, go, C.checks - 0.3, 0.4);
          K.txt(svg, 515, 1090, "PROOF", "lab mid sm");
          K.light(tl, srv, C.proof);
          K.popIn(tl, K.check(svg, 900, 1050, 22), C.proof + 0.1);
          var bd = AU.badge(svg, 540, 1380, "SESSION / TOKEN");
          K.pop(tl, bd, C.gives - 0.1);
          K.punch(tl, bd, C.says - 0.05, 1.05);
''')
FR["04-what"] = dict(note="Authorization asks the next thing: what are you allowed to do? It's checked on every request.", body='''
          var q = G.pill(svg, 540, 1060, "WHAT ARE YOU ALLOWED TO DO?", { align: "mid", size: 28, h: 52 });
          K.pop(tl, q, C.what - 0.15);
          var rows = ["GET  /posts", "POST /posts", "GET  /admin"].map(function (t, k) { return AU.req(svg, 1180 + k * 100, t); });
          rows.forEach(function (r, k) { K.pop(tl, r, C.allowed - 0.1 + k * 0.15); });
          [K.check(svg, 830, 1180, 20), K.check(svg, 830, 1280, 20), K.cross(svg, 830, 1380, 20)].forEach(function (m, k) {
            K.popIn(tl, m, C.checked - 0.05 + k * 0.25);
          });
          K.reveal(tl, K.txt(svg, 540, 1470, "EVERY REQUEST, EVERY TIME", "lab-fg mid"), C.every - 0.1);
''')
FR["05-403"] = dict(note="Logged in, but trying to delete someone else's post? You're known, not allowed. That's a 403.", body='''
          var r = AU.req(svg, 1070, "DELETE /posts/42");
          K.pop(tl, r, C.delete - 0.15);
          K.reveal(tl, K.txt(svg, 540, 1150, "THE POST BELONGS TO SOMEONE ELSE", "lab mid sm"), C.someone - 0.1);
          var kn = el("g", {}, svg);
          K.check(kn, 330, 1250, 22);
          K.txt(kn, 370, 1260, "KNOWN", "lab-fg");
          K.pop(tl, kn, C.known - 0.12);
          var na = el("g", {}, svg);
          K.cross(na, 620, 1250, 22);
          K.txt(na, 660, 1260, "NOT ALLOWED", "lab-fg");
          K.pop(tl, na, C.not - 0.12);
          K.popIn(tl, G.pill(svg, 540, 1400, "403 FORBIDDEN", { align: "mid", size: 40, h: 70 }), C.four - 0.12);
''')
FR["06-401"] = dict(note="No valid login at all is a 401, even though it's confusingly named Unauthorized.", body='''
          var who = el("g", {}, svg);
          K.person(who, 540, 1100, 0.9, true);
          K.qmark(who, 610, 1030, 24);
          K.pop(tl, who, C.valid - 0.2);
          K.reveal(tl, K.txt(svg, 540, 1220, "NO VALID LOGIN", "lab-fg mid"), C.login - 0.1);
          K.popIn(tl, G.pill(svg, 540, 1320, "401 UNAUTHORIZED", { align: "mid", size: 40, h: 70 }), C.four - 0.12);
          K.pop(tl, G.pill(svg, 540, 1440, "REALLY MEANS: NOT AUTHENTICATED", { align: "mid", size: 24, h: 44, outline: true }), C.confusingly - 0.1);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"logged": "logged", "allowed": "allowed", "both": "both",
                                  "authentication": "authentication", "authorization": "authorization"}, {}),
    ("f02-who", "02-who.html", {"authentication": "authentication", "who": "who", "prove": "prove",
                                "password": "password", "code": "code", "passkey": "passkey"}, {}),
    ("f03-token", "03-token.html", {"server": "server", "checks": "checks", "proof": "proof", "gives": "gives",
                                    "session": "session", "token": "token", "says": "says"}, {}),
    ("f04-what", "04-what.html", {"authorization": "authorization", "what": "what", "allowed": "allowed",
                                  "checked": "checked", "every": "every", "request": "request"}, {}),
    ("f05-403", "05-403.html", {"logged": "logged", "delete": "delete", "someone": "someone", "known": "known",
                                "not": "not", "allowed": "allowed", "four": "four", "three": "three"}, {}),
    ("f06-401", "06-401.html", {"valid": "valid", "login": "login", "four": "four", "one": "one",
                                "confusingly": "confusingly", "unauthorized": "unauthorized"}, {}),
    ("f07-recap", "07-recap.html", {"authentication": "authentication", "proves": "proves",
                                    "authorization": "authorization", "decides": "decides", "both": "both"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n45": "forty-five"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"allowed", "both", "authentication", "authorization"},
    {"authentication", "who", "password", "code", "passkey"},
    {"proof", "session", "token"},
    {"authorization", "what", "allowed", "every", "request"},
    {"delete", "known", "not", "allowed", "four", "three"},
    {"valid", "login", "four", "one", "unauthorized"},
    {"authentication", "who", "authorization", "what", "both"},
    {"save", "follow", "part", "forty-five"},
]

EPISODE = "44"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["WHO", "TOKEN", "WHAT", "403", "401"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["PROVE WHO YOU ARE", "SESSION OR TOKEN", "WHAT IS ALLOWED", "KNOWN, NOT ALLOWED", "NO LOGIN AT ALL"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("authentication", 0), ("authorization", 2)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["AUTHENTICATION = WHO", "AUTHORIZATION = WHAT"], ["authentication", "authorization"],
            "ALWAYS CHECK BOTH", "both")
write_close(EP, 45, "forty-five")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep44 templates written")
