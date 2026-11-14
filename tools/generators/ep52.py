import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd52-notify-retries"

# A generic design (labelled SIMPLIFIED): retries with exponential backoff, a dead-letter queue, idempotency keys,
# user preferences and per-user caps. Wait times, IDs and hours on screen are examples.
SCENE = KIT + r'''// Episode 52's picture: a notification as a small card on a phone, the queue as a row of boxes, sent IDs as a list.
var NT = (function () {
  var el = G.el;
  // one notification card: a dot and a title, centred at (cx, cy)
  function note(parent, cx, cy, title, w) {
    w = w || 360;
    var g = el("g", {}, parent);
    el("rect", { x: cx - w / 2, y: cy - 34, width: w, height: 68, rx: 14, class: "card-fg" }, g);
    el("circle", { cx: cx - w / 2 + 34, cy: cy, r: 10, class: "fg" }, g);
    K.txt(g, cx - w / 2 + 62, cy + 9, title, "lab-fg");
    return g;
  }
  // a queue: n boxes from x0 at y, step apart; returns the boxes
  function queue(parent, x0, y, n, step) {
    var out = [];
    for (var i = 0; i < n; i++) out.push(el("rect", { x: x0 + i * step - 30, y: y - 30, width: 60, height: 60, rx: 8, class: "card-fg" }, parent));
    return out;
  }
  return { note: note, queue: queue };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): don't let a retry send the same alert twice.", body='''
          var ph = el("g", {}, svg);
          el("rect", { x: 330, y: 990, width: 420, height: 400, rx: 36, class: "card" }, ph);
          var a = NT.note(svg, 540, 1110, "ORDER SHIPPED");
          var b = NT.note(svg, 540, 1200, "ORDER SHIPPED");
          K.cross(svg, 745, 1200, 22);
          var p = G.pill(svg, 540, 1330, "SAME ALERT, TWICE", { align: "mid", size: 28, h: 50 });
          K.txt(svg, 540, 1462, "NOTIFICATIONS · PART 2", "lab mid");
          K.punch(tl, b, C.twice - 0.05, 1.05);
          K.punch(tl, p, C.same - 0.05, 1.05);
''')
FR["02-retry"] = dict(note="Part two of our notification system. Providers fail, so a failed send is retried later, waiting longer each time.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          var w = K.server(top, 230, 1060, 96, "WORKER");
          var c = K.cloud(top, 830, 1080, "PROVIDER", 0.9);
          var ar = K.arrow(lines, [320, 1080], [710, 1080]);
          K.drawArrow(tl, ar, C.providers - 0.3, 0.4);
          K.popIn(tl, K.cross(svg, 520, 1080, 22), C.fail - 0.1);
          var axis = el("g", {}, svg);
          K.seg(axis, [180, 1330], [900, 1330], "ln-dim");
          K.pop(tl, axis, C.retried - 0.2);
          [[200, "TRY 1"], [330, "2"], [520, "3"], [880, "4"]].forEach(function (r, k) {
            var g = el("g", {}, svg);
            el("circle", { cx: r[0], cy: 1330, r: 12, class: "fg" }, g);
            K.txt(g, r[0], 1385, r[1], "lab-fg mid sm");
            K.pop(tl, g, C.later - 0.2 + k * 0.35);
          });
          K.reveal(tl, K.txt(svg, 540, 1460, "WAIT LONGER EACH TIME", "lab-fg mid"), C.longer - 0.1);
''')
FR["03-dlq"] = dict(note="After a few tries, it moves to a dead-letter queue, so one bad message never blocks the rest.", body='''
          K.txt(svg, 150, 1080, "QUEUE", "lab-fg");
          var dl = el("g", {}, svg);
          K.card(dl, 455, 1360, 420, 90, null, { lit: true });
          K.txt(dl, 455, 1450, "DEAD-LETTER QUEUE", "lab-fg mid");
          var q = NT.queue(svg, 200, 1150, 9, 85);
          var bad = el("g", {}, svg);
          el("rect", { x: 425, y: 1120, width: 60, height: 60, rx: 8, class: "k-dash" }, bad);
          K.txt(bad, 455, 1160, "!", "lab-fg mid");
          K.pop(tl, dl, C.dead - 0.2);
          tl.fromTo(bad, { y: 0 }, { y: 210, duration: 0.6, ease: "power2.inOut", immediateRender: false }, K.at(C.queue - 0.1));
          var go = K.arrow(svg, [620, 1060], [900, 1060]);
          K.drawArrow(tl, go, C.never - 0.2, 0.4);
          K.reveal(tl, K.txt(svg, 760, 1035, "THE REST KEEP MOVING", "lab mid sm"), C.blocks - 0.1);
''')
FR["04-dedupe"] = dict(note="But a retry can double-send. So each notification gets an ID, and the worker skips any ID it already sent.", body='''
          var a = NT.note(svg, 330, 1080, "ID 7F3", 300);
          var b = NT.note(svg, 330, 1200, "ID 7F3", 300);
          K.pop(tl, b, C.double - 0.15);
          var ids = K.sheet(svg, 600, 1020, 340, [{ t: "SENT IDS", c: "lab-fg" }, { t: "7F3", c: "k-code" }, { t: "2A9", c: "k-code-d" }], { lh: 50 });
          K.pop(tl, ids, C.worker - 0.15);
          K.popIn(tl, K.cross(svg, 505, 1200, 20), C.skips - 0.1);
          K.fade(tl, b, C.skips, 1, 0.3, 0.4);
          K.pop(tl, G.pill(svg, 540, 1360, "SEEN THIS ID? SKIP IT", { align: "mid", size: 28, h: 50 }), C.already - 0.12);
          K.txt(svg, 540, 1460, "SIMPLIFIED", "lab mid sm");
''')
FR["05-prefs"] = dict(note="Before sending, it checks the user's preferences: which channels they allow, and their quiet hours.", body='''
          var s = K.card(svg, 540, 1210, 560, 360, null, { lit: true });
          K.txt(svg, 540, 1080, "PREFERENCES", "lab-fg mid");
          K.pop(tl, s, C.preferences - 0.2);
          [["PUSH", true], ["SMS", false], ["EMAIL", true]].forEach(function (r, k) {
            var g = el("g", {}, svg), y = 1150 + k * 66;
            K.txt(g, 330, y + 10, r[0], "lab-fg");
            if (r[1]) K.check(g, 730, y, 20); else K.cross(g, 730, y, 20);
            K.pop(tl, g, C.channels - 0.1 + k * 0.2);
          });
          var qh = el("g", {}, svg);
          K.seg(qh, [300, 1335], [780, 1335], "ln-dim");
          K.txt(qh, 540, 1350 + 18, "QUIET 22:00 – 07:00", "lab-fg mid sm");
          K.pop(tl, qh, C.quiet - 0.12);
''')
FR["06-caps"] = dict(note="And it caps messages per user, bundling a burst of events into one digest instead of fifty pings.", body='''
          var dots = el("g", {}, svg);
          for (var i = 0; i < 18; i++) el("circle", { cx: 170 + (i % 6) * 46, cy: 1080 + Math.floor(i / 6) * 50, r: 12, class: "dotf" }, dots);
          K.pop(tl, dots, C.burst - 0.15);
          K.txt(svg, 285, 1270, "MANY EVENTS", "lab mid sm");
          var ar = K.arrow(svg, [460, 1130], [620, 1130]);
          K.drawArrow(tl, ar, C.digest - 0.35, 0.35);
          var env = el("g", {}, svg);
          K.envelope(env, 780, 1130, 200, true);
          K.txt(env, 780, 1270, "ONE DIGEST", "lab-fg mid sm");
          K.pop(tl, env, C.digest - 0.1);
          K.pop(tl, G.pill(svg, 540, 1400, "A CAP PER USER", { align: "mid", size: 28, h: 50, outline: true }), C.caps - 0.1);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"retry": "retry", "users": "users", "same": "same", "alert": "alert",
                                  "twice": "twice", "fix": "fix"}, {}),
    ("f02-retry", "02-retry.html", {"part": "part", "notification": "notification", "providers": "providers",
                                    "fail": "fail", "retried": "retried", "later": "later", "longer": "longer"}, {}),
    ("f03-dlq", "03-dlq.html", {"few": "few", "tries": "tries", "dead": "dead-letter", "queue": "queue",
                                "bad": "bad", "never": "never", "blocks": "blocks"}, {}),
    ("f04-dedupe", "04-dedupe.html", {"retry": "retry", "double": "double-send", "id": "id", "worker": "worker",
                                      "skips": "skips", "already": "already", "sent": "sent"}, {}),
    ("f05-prefs", "05-prefs.html", {"sending": "sending", "checks": "checks", "preferences": "preferences",
                                    "channels": "channels", "allow": "allow", "quiet": "quiet", "hours": "hours"}, {}),
    ("f06-caps", "06-caps.html", {"caps": "caps", "messages": "messages", "user": "user", "burst": "burst",
                                  "digest": "digest", "fifty": "fifty", "pings": "pings"}, {}),
    ("f07-recap", "07-recap.html", {"retry": "retry", "backoff": "backoff", "dedupe": "dedupe", "id": "id",
                                    "respect": "respect", "preferences": "preferences", "once": "once",
                                    "twice": "twice"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n53": "fifty-three"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"retry", "same", "alert", "twice", "fix"},
    {"providers", "fail", "retried", "longer"},
    {"dead-letter", "queue", "never", "blocks"},
    {"double-send", "id", "skips", "already"},
    {"preferences", "channels", "quiet", "hours"},
    {"caps", "burst", "digest", "fifty"},
    {"backoff", "dedupe", "id", "preferences", "once", "twice"},
    {"save", "follow", "part", "fifty-three"},
]

EPISODE = "52"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["RETRY", "DLQ", "DEDUPE", "PREFS", "CAPS"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["RETRY WITH BACKOFF", "DEAD-LETTER QUEUE", "DEDUPE BY ID", "USER PREFERENCES", "CAPS AND DIGESTS"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("backoff", 0), ("dedupe", 2), ("preferences", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["RETRY WITH BACKOFF", "DEDUPE BY ID", "RESPECT PREFERENCES"], ["backoff", "id", "preferences"],
            "SEND ONCE, NOT TWICE", "once")
write_close(EP, 53, "fifty-three")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep52 templates written")
