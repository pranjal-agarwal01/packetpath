import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd27-quiz-tcp-udp"

SCENE = KIT + r'''// Episode 27's picture (a quiz): the two answers as cards, then one app per step with its answer pill.
var QT = (function () {
  var el = G.el;
  // the answer: a white pill under the picture
  function answer(parent, text) {
    return G.pill(parent, 540, 1450, text, { align: "mid", size: 36, h: 62 });
  }
  // one of the two options on the cover: big name and a one-line promise
  function option(parent, cx, name, sub) {
    var g = K.card(parent, cx, 1150, 380, 170, null, { lit: true });
    K.txt(g, cx, 1150, name, "k-num");
    K.txt(g, cx, 1200, sub, "lab mid sm");
    return g;
  }
  // a video frame tile; late ones are dashed
  function tile(parent, x, y, n, late) {
    var g = el("g", {}, parent);
    el("rect", { x: x - 50, y: y - 34, width: 100, height: 68, rx: 8, class: late ? "k-dash" : "card-fg" }, g);
    K.txt(g, x, y + 9, "F" + n, late ? "lab mid sm" : "lab-fg mid sm");
    return g;
  }
  return { answer: answer, option: option, tile: tile };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): TCP or UDP, five apps, you pick. Everything is on screen at frame 1.", body='''
          var tcp = QT.option(svg, 325, "TCP", "RELIABLE, IN ORDER");
          var udp = QT.option(svg, 755, "UDP", "FAST, NO RESENDS");
          var qs = [0, 1, 2, 3, 4].map(function (k) { return K.qmark(svg, 300 + k * 120, 1325); });
          var pick = G.pill(svg, 540, 1450, "5 APPS · YOU PICK", { align: "mid", size: 30, h: 54 });
          K.punch(tl, tcp, C.tcp - 0.05, 1.05);
          K.punch(tl, udp, C.udp - 0.05, 1.05);
          qs.forEach(function (q, k) { K.punch(tl, q, C.five - 0.05 + k * 0.06, 1.15); });
          K.punch(tl, pick, C.pick - 0.05, 1.06);
''')
FR["02-email"] = dict(note="One: sending an email. Every word has to arrive, in order. TCP.", body='''
          K.envelope(svg, 540, 1110, 230, true);
          K.txt(svg, 540, 1245, "SENDING AN EMAIL", "lab-fg mid");
          [C.every, C.arrive, C.order].forEach(function (t, k) {
            var w = G.pill(svg, 370 + k * 170, 1335, "WORD " + (k + 1), { align: "mid", size: 24, h: 44, outline: true });
            K.pop(tl, w, t - 0.12);
          });
          K.popIn(tl, QT.answer(svg, "TCP"), C.tcp - 0.12);
''')
FR["03-dns"] = dict(note="Two: a DNS lookup. One tiny question, one tiny answer, no setup. Usually UDP.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), mv = el("g", {}, svg);
          K.seg(lines, [350, 1190], [770, 1190], "ln-dim");
          K.laptop(top, 250, 1180, "YOU");
          var dns = K.server(top, 840, 1170, 96, "DNS");
          var q = K.txt(svg, 560, 1150, "ONE QUESTION →", "lab-fg mid sm");
          K.reveal(tl, q, C.question - 0.15);
          K.travel(tl, K.packet(mv), [350, 1180], [770, 1180], C.question - 0.1, 0.6);
          K.light(tl, dns, C.question + 0.45);
          var a = K.txt(svg, 560, 1240, "← ONE ANSWER", "lab-fg mid sm");
          K.reveal(tl, a, C.answer - 0.15);
          K.travel(tl, K.packet(mv), [770, 1205], [350, 1205], C.answer - 0.1, 0.6);
          K.pop(tl, G.pill(svg, 540, 1335, "NO SETUP NEEDED", { align: "mid", size: 26, h: 46, outline: true }), C.setup - 0.12);
          K.popIn(tl, QT.answer(svg, "USUALLY UDP"), C.udp - 0.15);
''')
FR["04-video"] = dict(note="Three: a video call. A frame that shows up late is useless. Usually UDP.", body='''
          K.card(svg, 540, 1110, 400, 210, null, { lit: true });
          K.person(svg, 540, 1112, 1.05);
          K.txt(svg, 540, 1258, "VIDEO CALL", "lab-fg mid");
          var row = el("g", {}, svg), late = QT.tile(row, 690, 1326, 3, true);
          [1, 2, 4].forEach(function (n, k) { QT.tile(row, [390, 540, 840][k], 1326, n, false); });
          K.pop(tl, row, C.frame - 0.12);
          var lab = K.txt(svg, 690, 1392, "LATE", "lab-fg mid sm");
          K.reveal(tl, lab, C.late - 0.1);
          var x = K.cross(svg, 740, 1292, 18);
          K.popIn(tl, x, C.useless - 0.1);
          K.popIn(tl, QT.answer(svg, "USUALLY UDP"), C.udp - 0.15);
''')
FR["05-ssh"] = dict(note="Four: typing commands on a server over SSH. Every keystroke counts. TCP.", body='''
          var term = K.sheet(svg, 200, 1030, 680, [{ t: "$ ssh you@server" }, { t: "$ ls -la_", c: "k-code-d" }]);
          K.punch(tl, term, C.ssh - 0.05, 1.03);
          var keys = el("g", {}, svg);
          ["L", "S", "-", "L", "A"].forEach(function (c, k) {
            var g = el("g", {}, keys), x = 300 + k * 120;
            el("rect", { x: x - 36, y: 1270, width: 72, height: 66, rx: 10, class: "card-fg" }, g);
            K.txt(g, x, 1314, c, "mono-fg mid");
            K.pop(tl, g, C.keystroke - 0.25 + k * 0.07);
          });
          K.reveal(tl, K.txt(svg, 540, 1380, "EVERY KEY COUNTS", "lab mid sm"), C.counts - 0.1);
          K.popIn(tl, QT.answer(svg, "TCP"), C.tcp - 0.12);
''')
FR["06-game"] = dict(note="Five: player positions in a fast online game. Old positions are worthless. Usually UDP.", body='''
          K.card(svg, 540, 1170, 620, 260, null, {});
          K.txt(svg, 540, 1080, "ONLINE GAME", "lab mid sm");
          var old = el("g", {}, svg);
          [[330, 1250], [400, 1205], [470, 1180], [545, 1170]].forEach(function (p, k) {
            el("circle", { cx: p[0], cy: p[1], r: 9, class: "dotf", opacity: 0.35 + k * 0.12 }, old);
          });
          var me = el("circle", { cx: 0, cy: 0, r: 16, class: "fg" }, svg);
          tl.fromTo(me, { attr: { cx: 545, cy: 1170 } }, { attr: { cx: 700, cy: 1150 }, duration: 0.9, ease: "power1.inOut" }, K.at(C.positions - 0.2));
          var lab = K.txt(svg, 700, 1110, "NOW", "lab-fg mid sm");
          K.reveal(tl, lab, C.positions + 0.5);
          var ring = el("rect", { x: 305, y: 1145, width: 265, height: 130, rx: 16, class: "k-dash" }, svg);
          ring.setAttribute("style", "fill: none");
          K.reveal(tl, ring, C.old - 0.12);
          K.fade(tl, old, C.worthless - 0.1, 1, 0.25, 0.4);
          K.pop(tl, G.pill(svg, 438, 1335, "OLD = WORTHLESS", { align: "mid", size: 24, h: 44, outline: true }), C.worthless - 0.12);
          K.popIn(tl, QT.answer(svg, "USUALLY UDP"), C.udp - 0.15);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"quiz": "quiz", "tcp": "tcp", "udp": "udp", "five": "five", "pick": "pick"}, {}),
    ("f02-email", "02-email.html", {"one": "one", "email": "email", "every": "every", "arrive": "arrive",
                                    "order": "order", "tcp": "tcp"}, {}),
    ("f03-dns", "03-dns.html", {"two": "two", "dns": "dns", "question": "question", "answer": "answer",
                                "setup": "setup", "usually": "usually", "udp": "udp"}, {}),
    ("f04-video", "04-video.html", {"three": "three", "video": "video", "frame": "frame", "late": "late",
                                    "useless": "useless", "usually": "usually", "udp": "udp"}, {}),
    ("f05-ssh", "05-ssh.html", {"four": "four", "typing": "typing", "server": "server", "ssh": "ssh",
                                "keystroke": "keystroke", "counts": "counts", "tcp": "tcp"}, {}),
    ("f06-game", "06-game.html", {"five": "five", "player": "player", "positions": "positions", "game": "game",
                                  "old": "old", "worthless": "worthless", "usually": "usually", "udp": "udp"}, {}),
    ("f07-recap", "07-recap.html", {"every": "every", "tcp": "tcp", "late": "late", "udp": "udp", "right": "right"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n28": "twenty-eight"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"quiz", "tcp", "udp", "five", "pick"},
    {"email", "every", "arrive", "order", "tcp"},
    {"dns", "question", "answer", "setup", "udp"},
    {"video", "late", "useless", "udp"},
    {"ssh", "keystroke", "counts", "tcp"},
    {"game", "old", "worthless", "udp"},
    {"byte", "tcp", "late", "useless", "udp", "right"},
    {"save", "follow", "part", "twenty-eight"},
]

EPISODE = "27"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["EMAIL", "DNS", "VIDEO", "SSH", "GAME"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # the strip names the apps, not the answers, so it can show them from frame 1
# Step tag per frame (the recap and close share one).
TAGS = ["THE QUESTION"] + ["APP 0%d" % (k + 1) for k in range(5)] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("tcp", 0), ("udp", 2)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["EVERY BYTE → TCP", "LATE = USELESS → UDP"], ["tcp", "udp"], "HOW MANY DID YOU GET RIGHT?", "right")
write_close(EP, 28, "twenty-eight")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep27 templates written")
