import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd33-retry-storm"

SCENE = KIT + r'''// Episode 33's picture (a failure pattern, after the Google SRE book's "Addressing Cascading Failures" and the
// AWS Builders' Library on backoff and jitter): clients as phones, one slow server with a load meter, retries as
// arrows that come back, and the 3 x 3 x 3 stack of retrying layers.
var RS = (function () {
  var el = G.el;
  // a stack block in the server's queue
  function block(parent, y, label, lit) {
    var g = el("g", {}, parent);
    el("rect", { x: 600, y: y - 34, width: 300, height: 68, rx: 10, class: lit ? "card-fg" : "card" }, g);
    K.txt(g, 750, y + 10, label, lit ? "lab-fg mid" : "lab mid");
    return g;
  }
  // a node in the storm cycle
  function node(parent, x, y, text) {
    return G.pill(parent, x, y, text, { align: "mid", size: 26, h: 48, outline: true });
  }
  return { block: block, node: node };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): two slow seconds, and your own retries keep the service from recovering.", body='''
          var two = G.pill(svg, 540, 1050, "2 SLOW SECONDS", { align: "mid", size: 30, h: 54, outline: true });
          var srv = K.server(svg, 540, 1180, 100, null);
          var load = K.meter(svg, 330, 1320, 420, 1);
          K.txt(svg, 540, 1380, "LOAD: STUCK AT 100%", "lab-fg mid");
          [[200, 1150], [880, 1150]].forEach(function (p) { K.phone(svg, p[0], p[1], null, 0.7); });
          K.arrow(svg, [250, 1150], [440, 1170]);
          K.arrow(svg, [830, 1150], [640, 1170]);
          var pill = G.pill(svg, 540, 1460, "YOUR RETRIES KEEP IT DOWN", { align: "mid", size: 30, h: 54 });
          K.punch(tl, two, C.slow - 0.05, 1.06);
          K.punch(tl, load, C.retries - 0.05, 1.05);
          K.punch(tl, pill, C.recover - 0.05, 1.05);
''')
FR["02-timeout"] = dict(note="A server slows down, requests time out, and every client tries again.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          var srv = K.server(top, 820, 1210, 100, "SERVER");
          var ys = [1080, 1220, 1360];
          ys.forEach(function (y) { K.phone(top, 220, y, null, 0.62); });
          ys.forEach(function (y) { K.seg(lines, [270, y], [720, 1210], "ln"); });
          K.pop(tl, G.pill(svg, 820, 1060, "SLOW", { align: "mid", size: 28, h: 48 }), C.slows - 0.15);
          var xs = el("g", {}, svg);
          ys.forEach(function (y) { K.cross(xs, 495, (y + 1210) / 2, 18); });
          K.pop(tl, xs, C.time - 0.15);
          var rt = el("g", {}, svg);
          ys.forEach(function (y) { G.pill(rt, 330, y - 70, "AGAIN", { align: "mid", size: 22, h: 36 }); });
          K.pop(tl, rt, C.tries - 0.15);
''')
FR["03-twice"] = dict(note="Now the slow server gets those requests twice, plus all the new ones.", body='''
          K.server(svg, 280, 1220, 110, "SLOW SERVER");
          K.txt(svg, 750, 1450, "ITS QUEUE", "lab mid");
          var first = RS.block(svg, 1370, "FIRST TRIES", false);
          var again = RS.block(svg, 1290, "RETRIES", true);
          var fresh = RS.block(svg, 1210, "NEW REQUESTS", true);
          K.pop(tl, again, C.twice - 0.15);
          K.pop(tl, fresh, C.new - 0.15);
          K.pop(tl, G.pill(svg, 750, 1110, "MORE WORK, SAME SPEED", { align: "mid", size: 24, h: 44, outline: true }), C.new + 0.35);
''')
FR["04-storm"] = dict(note="It slows down more, more requests fail, and they retry too. That's a retry storm.", body='''
          var a = RS.node(svg, 540, 1060, "SLOWER"), b = RS.node(svg, 790, 1300, "MORE FAIL"), c = RS.node(svg, 290, 1300, "MORE RETRIES");
          var ab = K.arrow(svg, [610, 1085], [740, 1265]), bc = K.arrow(svg, [690, 1300], [430, 1300]), ca = K.arrow(svg, [320, 1270], [470, 1090]);
          K.pop(tl, a, C.slows - 0.15);
          K.drawArrow(tl, ab, C.more - 0.2, 0.3);
          K.pop(tl, b, C.fail - 0.15);
          K.drawArrow(tl, bc, C.retry - 0.3, 0.3);
          K.pop(tl, c, C.retry - 0.05);
          K.drawArrow(tl, ca, C.retry + 0.3, 0.3);
          K.popIn(tl, G.pill(svg, 540, 1450, "RETRY STORM", { align: "mid", size: 32, h: 58 }), C.storm - 0.15);
''')
FR["05-stack"] = dict(note="Stack it: three layers that each try three times turn one request into twenty-seven.", body='''
          var xs = [175, 405, 635, 865], names = ["LAYER 1", "LAYER 2", "LAYER 3", "DATABASE"], ns = ["1", "3", "9", "27"];
          var cards = xs.map(function (x, k) {
            var g = el("g", {}, svg);
            K.card(g, x, 1190, 160, 150, null, { lit: k === 3 });
            K.txt(g, x, 1150, names[k], "lab mid sm");
            return g;
          });
          var nums = xs.map(function (x, k) { return K.txt(svg, x, 1235, ns[k], "k-num"); });
          [0, 1, 2].forEach(function (k) {
            K.arrow(svg, [xs[k] + 86, 1190], [xs[k + 1] - 86, 1190]);
            K.txt(svg, (xs[k] + xs[k + 1]) / 2, 1160, "×3", "lab-fg mid sm");
          });
          K.reveal(tl, nums[0], C.three - 0.15);
          K.reveal(tl, nums[1], C.each - 0.1);
          K.reveal(tl, nums[2], C.times - 0.1);
          K.popIn(tl, nums[3], C.twentyseven - 0.15);
          K.pop(tl, G.pill(svg, 540, 1420, "1 REQUEST → 27 CALLS AT THE BOTTOM", { align: "mid", size: 26, h: 46, outline: true }), C.twentyseven + 0.2);
''')
FR["06-fix"] = dict(note="The fix: back off, wait longer each time, add random jitter, and cap retries at one layer.", body='''
          K.seg(svg, [140, 1160], [940, 1160], "ln");
          K.txt(svg, 140, 1120, "TIME →", "lab sm");
          var gaps = [160, 260, 460, 860];
          // the dots jitter; their labels stay put
          var dots = gaps.map(function (x, k) {
            var g = el("g", {}, svg);
            el("circle", { cx: x, cy: 1160, r: 12, class: "fg" }, g);
            K.pop(tl, K.txt(svg, x, 1215, "TRY " + (k + 1), "lab mid sm"), C.longer - 0.3 + k * 0.12);
            return g;
          });
          var back = G.pill(svg, 540, 1060, "WAIT 1s, THEN 2s, THEN 4s", { align: "mid", size: 26, h: 46, outline: true });
          K.pop(tl, back, C.back - 0.15);
          dots.forEach(function (d, k) { K.pop(tl, d, C.longer - 0.3 + k * 0.12); });
          dots.forEach(function (d, k) {
            tl.fromTo(d, { x: 0 }, { x: [14, -18, 22, -12][k], duration: 0.35, ease: "power2.out", immediateRender: false }, K.at(C.jitter - 0.05 + k * 0.05));
          });
          K.pop(tl, K.txt(svg, 540, 1300, "+ RANDOM JITTER: CLIENTS DON'T SYNC UP", "lab-fg mid sm"), C.jitter - 0.1);
          K.pop(tl, G.pill(svg, 540, 1420, "RETRY AT ONE LAYER ONLY", { align: "mid", size: 30, h: 54 }), C.cap - 0.15);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"two": "two", "slow": "slow", "seconds": "seconds", "retries": "retries",
                                  "service": "service", "recover": "recover"}, {}),
    ("f02-timeout", "02-timeout.html", {"server": "server", "slows": "slows", "requests": "requests", "time": "time",
                                        "every": "every", "client": "client", "tries": "tries"}, {}),
    ("f03-twice", "03-twice.html", {"slow": "slow", "server": "server", "requests": "requests", "twice": "twice",
                                    "new": "new"}, {}),
    ("f04-storm", "04-storm.html", {"slows": "slows", "more": "more", "fail": "fail", "retry": "retry",
                                    "storm": "storm"}, {}),
    ("f05-stack", "05-stack.html", {"stack": "stack", "three": "three", "layers": "layers", "each": "each",
                                    "times": "times", "twentyseven": "twenty-seven"}, {}),
    ("f06-fix", "06-fix.html", {"fix": "fix", "back": "back", "longer": "longer", "jitter": "jitter", "cap": "cap",
                                "layer": "layer"}, {}),
    ("f07-recap", "07-recap.html", {"slow": "slow", "retry": "retry", "slower": "slower", "back": "back",
                                    "storm": "storm"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n34": "thirty-four"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"two", "slow", "seconds", "retries", "recover"},
    {"slows", "time", "every", "tries"},
    {"twice", "new"},
    {"slows", "fail", "retry", "storm"},
    {"three", "layers", "twenty-seven"},
    {"back", "longer", "jitter", "cap"},
    {"slow", "retry", "slower", "back", "jitter", "cap", "storm"},
    {"save", "follow", "part", "thirty-four"},
]

EPISODE = "33"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["SLOW", "TWICE", "STORM", "STACK", "FIX"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["TIMEOUTS", "DOUBLE LOAD", "THE STORM", "3 × 3 × 3 = 27", "BACK OFF + JITTER"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("slow", 0), ("retry", 1), ("slower", 2)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["SLOW", "RETRY", "SLOWER"], ["slow", "retry", "slower"], "BACK OFF · JITTER · CAP", "back")
write_close(EP, 34, "thirty-four")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep33 templates written")
