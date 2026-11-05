import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS, tighten_recap

EP = "sd36-tls-handshake"

SCENE = KIT + r'''// Episode 36's picture (TLS 1.3, RFC 8446, simplified): your browser on the left, the server on the right, the
// handshake messages as cards between them. Keys are drawn as keys; the shared secret is a white key on each side.
var TL = (function () {
  var el = G.el;
  function ends(parent) {
    K.browser(parent, 200, 1150, 190, 140, "BROWSER");
    return K.server(parent, 880, 1140, 90, "SERVER");
  }
  // a handshake message card between the two ends
  function msg(parent, title, rows) {
    rows = rows.map(function (r) { return { t: r.t, c: "k-code sm" }; });
    return K.sheet(parent, 290, 1300, 500, [{ t: title, c: "lab-fg" }].concat(rows), { lh: 46, pad: 24 });
  }
  return { ends: ends, msg: msg };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): your HTTPS key never crosses the internet; both sides make it.", body='''
          TL.ends(svg);
          var lk = K.key(svg, 200, 1030, 1.1), rk = K.key(svg, 880, 1030, 1.1);
          K.seg(svg, [310, 1150], [770, 1150], "dash");
          var mid = el("g", {}, svg);
          K.key(mid, 540, 1250, 1, true);
          K.cross(mid, 600, 1225, 18);
          K.txt(mid, 540, 1320, "NEVER SENT", "lab-fg mid");
          var pill = G.pill(svg, 540, 1450, "MADE ON BOTH ENDS", { align: "mid", size: 30, h: 54 });
          K.punch(tl, mid, C.never - 0.05, 1.08);
          K.punch(tl, lk, C.both - 0.05, 1.12);
          K.punch(tl, rk, C.sides - 0.05, 1.12);
          K.punch(tl, pill, C.sides + 0.1, 1.05);
''')
FR["02-hello"] = dict(note="First, your browser says hello: the ciphers it supports, and a public key share.", body='''
          TL.ends(svg);
          var a = K.arrow(svg, [310, 1150], [770, 1150]);
          K.drawArrow(tl, a, C.hello - 0.15, 0.4);
          var m = TL.msg(svg, "CLIENT HELLO", [{ t: "ciphers: AES, ChaCha20" }, { t: "key share: A" }]);
          K.pop(tl, m.box, C.hello);
          K.pop(tl, m.rows[0], C.hello);
          K.pop(tl, m.rows[1], C.ciphers - 0.15);
          K.pop(tl, m.rows[2], C.share - 0.15);
''')
FR["03-reply"] = dict(note="The server picks a cipher and answers with its own public key share.", body='''
          TL.ends(svg);
          var a = K.arrow(svg, [770, 1150], [310, 1150]);
          K.drawArrow(tl, a, C.answers - 0.15, 0.4);
          var m = TL.msg(svg, "SERVER HELLO", [{ t: "cipher: AES" }, { t: "key share: B" }]);
          K.pop(tl, m.box, C.picks - 0.15);
          K.pop(tl, m.rows[0], C.picks - 0.15);
          K.pop(tl, m.rows[1], C.cipher - 0.15);
          K.pop(tl, m.rows[2], C.share - 0.15);
''')
FR["04-secret"] = dict(note="Each side mixes the other's share with its own private key. Both get the same secret.", body='''
          K.txt(svg, 300, 1050, "BROWSER", "lab mid");
          K.txt(svg, 780, 1050, "SERVER", "lab mid");
          var sh = el("g", {}, svg);
          K.txt(sh, 300, 1120, "share B", "k-code mid");
          K.txt(sh, 780, 1120, "share A", "k-code mid");
          K.pop(tl, sh, C.share - 0.15);
          var pr = el("g", {}, svg);
          K.txt(pr, 300, 1190, "+ private a", "k-code mid");
          K.txt(pr, 780, 1190, "+ private b", "k-code mid");
          K.pop(tl, pr, C.private - 0.15);
          var sec = el("g", {}, svg);
          K.key(sec, 300, 1300, 1.2);
          K.key(sec, 780, 1300, 1.2);
          K.txt(sec, 300, 1370, "SECRET", "lab-fg mid");
          K.txt(sec, 780, 1370, "SECRET", "lab-fg mid");
          K.txt(sec, 540, 1318, "=", "k-num");
          K.pop(tl, sec, C.same - 0.15);
          K.pop(tl, G.pill(svg, 540, 1450, "NOBODY WATCHING CAN WORK IT OUT", { align: "mid", size: 24, h: 44, outline: true }), C.secret + 0.1);
''')
FR["05-cert"] = dict(note="Then the server proves who it is, with a certificate signed by an authority your device trusts.", body='''
          var cert = el("g", {}, svg);
          K.card(cert, 470, 1200, 560, 280, null, { lit: true });
          K.txt(cert, 470, 1110, "CERTIFICATE", "lab-fg mid");
          K.txt(cert, 470, 1180, "example.com", "k-code mid", 36);
          K.txt(cert, 470, 1240, "+ proof it holds the key", "k-code-d mid", 26);
          K.pop(tl, cert, C.certificate - 0.15);
          var seal = el("g", {}, svg);
          el("circle", { cx: 852, cy: 1250, r: 82, class: "card-fg" }, seal);
          K.txt(seal, 852, 1243, "SIGNED", "lab-fg mid sm");
          K.txt(seal, 852, 1275, "BY A CA", "lab mid sm");
          K.popIn(tl, seal, C.signed - 0.1);
          var ok = el("g", {}, svg);
          K.check(ok, 330, 1420, 20);
          K.txt(ok, 365, 1430, "YOUR DEVICE TRUSTS THAT CA", "lab-fg");
          K.pop(tl, ok, C.trusts - 0.2);
''')
FR["06-encrypt"] = dict(note="That secret becomes the keys, and everything after is encrypted, in just one round trip.", body='''
          var lines = el("g", {}, svg), mv = el("g", {}, svg);
          TL.ends(svg);
          K.seg(lines, [310, 1150], [770, 1150], "ln-fg");
          var lk = el("g", {}, svg);
          K.lock(lk, 540, 1150, 1);
          K.popIn(tl, lk, C.encrypted - 0.15);
          [0, 1, 2].forEach(function (k) {
            var p = K.packet(mv, 18);
            K.travel(tl, p, [330, 1205], [750, 1205], C.everything - 0.1 + k * 0.35, 0.8);
          });
          K.popIn(tl, G.pill(svg, 540, 1420, "TLS 1.3: ONE ROUND TRIP", { align: "mid", size: 30, h: 54 }), C.round - 0.15);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"https": "https", "key": "key", "never": "never", "crosses": "crosses",
                                  "internet": "internet", "once": "once", "both": "both", "sides": "sides"}, {}),
    ("f02-hello", "02-hello.html", {"firstw": "first", "browser": "browser", "hello": "hello", "ciphers": "ciphers",
                                    "supports": "supports", "public": "public", "key": "key", "share": "share"}, {}),
    ("f03-reply", "03-reply.html", {"server": "server", "picks": "picks", "cipher": "cipher", "answers": "answers",
                                    "own": "own", "public": "public", "share": "share"}, {}),
    ("f04-secret", "04-secret.html", {"each": "each", "mixes": "mixes", "share": "share", "private": "private",
                                      "both": "both", "same": "same", "secret": "secret"}, {}),
    ("f05-cert", "05-cert.html", {"server": "server", "proves": "proves", "certificate": "certificate",
                                  "signed": "signed", "authority": "authority", "device": "device",
                                  "trusts": "trusts"}, {}),
    ("f06-encrypt", "06-encrypt.html", {"secret": "secret", "keys": "keys", "everything": "everything",
                                        "encrypted": "encrypted", "one": "one", "round": "round", "trip": "trip"}, {}),
    ("f07-recap", "07-recap.html", {"hello": "hello", "shares": "shares", "secret": "secret", "proof": "proof",
                                    "encrypt": "encrypt", "never": "never"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n37": "thirty-seven"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"https", "key", "never", "crosses", "once"},
    {"hello", "ciphers", "public", "key", "share"},
    {"picks", "cipher", "own", "share"},
    {"mixes", "private", "key", "same", "secret"},
    {"proves", "certificate", "signed", "authority", "trusts"},
    {"keys", "encrypted", "one", "round", "trip"},
    {"hello", "shares", "secret", "proof", "encrypt", "never", "sent"},
    {"save", "follow", "part", "thirty-seven"},
]

EPISODE = "36"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["HELLO", "REPLY", "SECRET", "PROOF", "LOCK"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["CLIENT HELLO", "SERVER HELLO", "SHARED SECRET", "CERTIFICATE", "ENCRYPTED"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("hello", 0), ("shares", 1), ("secret", 2), ("proof", 3), ("encrypt", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["HELLO", "SHARES", "SECRET", "PROOF", "ENCRYPT"], ["hello", "shares", "secret", "proof", "encrypt"],
            "MADE ON BOTH ENDS, NEVER SENT", "never")
tighten_recap(EPS, EP)
write_close(EP, 37, "thirty-seven")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep36 templates written")
