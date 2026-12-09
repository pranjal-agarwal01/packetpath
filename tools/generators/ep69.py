import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd69-google-signin"

# OAuth 2.0 authorization code flow (RFC 6749 4.1) plus the OpenID Connect ID token (OIDC Core 1.0), simplified:
# redirect, login at Google, code back, code + secret for tokens, signed ID token checked by the app.
SCENE = KIT + r'''// Episode 69's pictures: the browser, the app's server and Google as a lit card; a code ticket and an ID token sheet.
var GS = (function () {
  var el = G.el;
  function google(parent, cx, cy, w, h) {
    return K.card(parent, cx, cy, w || 240, h || 170, "GOOGLE", { lit: true, size: 34 });
  }
  return { google: google };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): you tap Sign in with Google, and you're in. Five steps just happened.", body='''
          var b = K.browser(svg, 540, 1090, 600, 250);
          var btn = K.card(svg, 540, 1110, 470, 84, "SIGN IN WITH GOOGLE", { lit: true, size: 28 });
          var ok = el("g", {}, svg);
          K.check(ok, 420, 1300, 24);
          K.txt(ok, 460, 1311, "YOU'RE IN", "lab-fg");
          var p = G.pill(svg, 540, 1430, "5 STEPS JUST HAPPENED", { align: "mid", size: 30, h: 54 });
          K.punch(tl, btn, C.tap - 0.05, 1.06);
          K.punch(tl, ok, C.in2 - 0.05, 1.1);
          K.punch(tl, p, C.five - 0.05, 1.06);
''')
FR["02-redirect"] = dict(note="The app sends your browser to Google, saying which app it is.", body='''
          var b = K.browser(svg, 250, 1110, 260, 180, "YOUR BROWSER");
          var ar = K.arrow(svg, [400, 1110], [690, 1110]);
          K.drawArrow(tl, ar, C.sends - 0.1);
          var g = GS.google(svg, 830, 1110);
          K.pop(tl, g, C.google - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1400, "CLIENT ID = WHICH APP", { align: "mid", size: 28, h: 52 }), C.which - 0.1);
''')
FR["03-login"] = dict(note="You log in on Google's page, so the app never sees your password.", body='''
          var pg = el("g", {}, svg);
          K.browser(pg, 540, 1110, 560, 280);
          K.txt(pg, 540, 1030, "GOOGLE SIGN-IN PAGE", "lab-fg mid sm");
          el("rect", { x: 330, y: 1065, width: 420, height: 58, rx: 10, class: "card" }, pg);
          K.txt(pg, 352, 1103, "EMAIL", "lab sm");
          el("rect", { x: 330, y: 1145, width: 420, height: 58, rx: 10, class: "card-fg" }, pg);
          K.txt(pg, 352, 1183, "PASSWORD  ••••••", "lab-fg sm");
          K.pop(tl, pg, C.log - 0.15);
          var lk = K.lock(svg, 790, 1180, 0.7);
          K.popIn(tl, lk, C.page - 0.1);
          K.pop(tl, G.pill(svg, 540, 1400, "THE APP NEVER SEES IT", { align: "mid", size: 28, h: 52, outline: true }), C.never - 0.12);
''')
FR["04-code"] = dict(note="Google sends you back with a one-time code.", body='''
          var g = GS.google(svg, 230, 1110);
          var b = K.browser(svg, 850, 1110, 240, 170, "THE APP");
          var ar = K.arrow(svg, [370, 1110], [710, 1110]);
          K.drawArrow(tl, ar, C.back - 0.15);
          var tk = K.card(svg, 540, 1040, 170, 64, "CODE", { lit: true, size: 28, rx: 32 });
          K.popIn(tl, tk, C.onetime - 0.1);
          K.pop(tl, G.pill(svg, 540, 1380, "ONE USE · EXPIRES FAST", { align: "mid", size: 28, h: 52, outline: true }), C.code - 0.05);
''')
FR["05-swap"] = dict(note="The app's server trades that code, plus its secret, for tokens.", body='''
          var s = K.server(svg, 220, 1060, 110, "APP SERVER");
          var g = GS.google(svg, 850, 1110);
          var a1 = K.arrow(svg, [370, 1070], [720, 1070]);
          K.drawArrow(tl, a1, C.trades - 0.1);
          K.reveal(tl, K.txt(svg, 545, 1040, "CODE + SECRET", "lab-fg mid sm"), C.secret - 0.2);
          var a2 = K.arrow(svg, [720, 1150], [370, 1150]);
          K.drawArrow(tl, a2, C.tokens - 0.25);
          K.reveal(tl, K.txt(svg, 545, 1200, "TOKENS", "lab-fg mid"), C.tokens - 0.05);
''')
FR["06-idtoken"] = dict(note="Google signs the ID token, which says who you are. The app checks it.", body='''
          var sh = K.sheet(svg, 230, 1000, 620, [{ t: "ID TOKEN", c: "lab-fg" }, { t: "name   YOU" },
            { t: "email  you@example.com" }, { t: "signed GOOGLE" }]);
          K.pop(tl, sh, C.id - 0.15);
          var ok = el("g", {}, svg);
          K.check(ok, 420, 1330, 26);
          K.txt(ok, 465, 1341, "THE APP CHECKS IT", "lab-fg");
          K.pop(tl, ok, C.checks - 0.15);
          K.punch(tl, sh, C.who - 0.05, 1.04);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"tap": "tap", "google": "google", "in2": "in", "five": "five", "steps": "steps"}, {}),
    ("f02-redirect", "02-redirect.html", {"app": "app", "sends": "sends", "browser": "browser", "google": "google",
                                          "which": "which"}, {}),
    ("f03-login", "03-login.html", {"log": "log", "google": "google's", "page": "page", "never": "never",
                                    "password": "password"}, {}),
    ("f04-code", "04-code.html", {"google": "google", "back": "back", "onetime": "one-time", "code": "code"}, {}),
    ("f05-swap", "05-swap.html", {"server": "server", "trades": "trades", "code": "code", "secret": "secret",
                                  "tokens": "tokens"}, {}),
    ("f06-idtoken", "06-idtoken.html", {"signs": "signs", "id": "id", "token": "token", "who": "who",
                                        "checks": "checks"}, {}),
    ("f07-recap", "07-recap.html", {"password": "password", "shared": "shared", "trusts": "trusts",
                                    "signed": "signed", "answer": "answer"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "this", "follow": "follow", "n70": "seventy"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"tap", "google", "five", "steps"},
    {"sends", "browser", "google", "which"},
    {"google's", "page", "never", "password"},
    {"back", "one-time", "code"},
    {"server", "code", "secret", "tokens"},
    {"signs", "id", "token", "who", "checks"},
    {"password", "shared", "trusts", "signed"},
    {"save", "follow", "part", "seventy"},
]

EPISODE = "69"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["REDIR", "LOGIN", "CODE", "SWAP", "VERIFY"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["OFF TO GOOGLE", "LOG IN AT GOOGLE", "A ONE-TIME CODE", "CODE FOR TOKENS", "THE SIGNED ID TOKEN"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("password", 1), ("signed", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["PASSWORD ONLY AT GOOGLE", "APP GETS A SIGNED TOKEN"], ["password", "trusts"],
            "NO PASSWORD EVER SHARED", "answer")
write_close(EP, 70, "seventy")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep69 templates written")
