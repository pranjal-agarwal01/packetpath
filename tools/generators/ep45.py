import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd45-notify-part1"

# A common notification-system design, simplified: one API, a queue and workers per channel, a provider per channel
# (APNs / FCM for push, an SMS gateway, an email service). No numbers.
SCENE = KIT + r'''// Episode 45's pictures: a queue as a short tube of job boxes, one per channel, with a worker at its end.
var NT = (function () {
  var el = G.el;
  // a tube from x0 to x1 at y with n job boxes; g.boxes are the boxes, g.lab the channel name on its left
  function tube(parent, x0, x1, y, n, label) {
    var g = el("g", {}, parent), out = [], h = 64;
    el("rect", { x: x0, y: y - h / 2, width: x1 - x0, height: h, rx: h / 2, class: "card" }, g);
    var step = (x1 - x0 - 40) / n;
    for (var i = 0; i < n; i++) {
      out.push(el("rect", { x: x0 + 20 + i * step + 5, y: y - 16, width: step - 10, height: 32, rx: 5, class: "card-fg" }, g));
    }
    if (label) g.lab = K.txt(g, x0 - 20, y + 10, label, "lab-fg end");
    g.boxes = out;
    return g;
  }
  return { tube: tube };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): don't build three notification systems; build one.", body='''
          var three = el("g", {}, svg);
          [["PUSH", 240], ["SMS", 540], ["EMAIL", 840]].forEach(function (r) {
            K.card(three, r[1], 1080, 230, 90, r[0] + " SYSTEM", { dash: true, size: 24 });
            K.cross(three, r[1] + 105, 1040, 20);
          });
          var one = el("g", {}, svg);
          K.card(one, 540, 1300, 560, 110, "ONE NOTIFICATION API", { lit: true, size: 32 });
          K.txt(one, 540, 1410, "PUSH · SMS · EMAIL", "lab-fg mid");
          K.punch(tl, three, C.three - 0.05, 1.04);
          K.punch(tl, one, C.one - 0.05, 1.06);
''')
FR["02-api"] = dict(note="Every service calls one notification API with who, what, and which channels.", body='''
          var svc = el("g", {}, svg);
          [["ORDERS", 1030], ["CHAT", 1150], ["LOGIN", 1270]].forEach(function (r) {
            K.card(svc, 200, r[1], 200, 80, r[0], { size: 24 });
            K.arrow(svc, [305, r[1]], [520, 1150]);
          });
          var api = K.card(svg, 680, 1150, 300, 110, "NOTIFY API", { lit: true, size: 30 });
          K.pop(tl, svc, C.service - 0.2);
          K.pop(tl, api, C.notification - 0.15);
          var req = K.sheet(svg, 250, 1340, 580, [{ t: "who:      user 42", c: "k-code" }, { t: "what:     order shipped", c: "k-code-d" },
            { t: "channels: push, email", c: "k-code-d" }], { lh: 46 });
          K.pop(tl, req, C.who - 0.15);
          K.fade(tl, req.rows[1], C.what - 0.1, 0.4, 1, 0.25);
          K.fade(tl, req.rows[2], C.channels - 0.1, 0.4, 1, 0.25);
''')
FR["03-enqueue"] = dict(note="The API checks the request, saves it, and drops one job per channel onto a queue.", body='''
          var api = K.card(svg, 200, 1180, 220, 100, "API", { lit: true, size: 30 });
          var ck = el("g", {}, svg);
          K.check(ck, 200, 1300, 22);
          K.txt(ck, 200, 1370, "CHECKED", "lab-fg mid sm");
          K.pop(tl, ck, C.checks - 0.15);
          var d = K.db(svg, 470, 1130, 70, 90, "SAVED", true);
          K.pop(tl, d, C.saves - 0.15);
          var jobs = el("g", {}, svg);
          [["PUSH JOB", 1080], ["EMAIL JOB", 1230]].forEach(function (r) {
            K.arrow(jobs, [560, 1170], [690, r[1]]);
            K.card(jobs, 810, r[1], 220, 76, r[0], { lit: true, size: 24 });
          });
          K.pop(tl, jobs, C.job - 0.2);
          K.pop(tl, G.pill(svg, 760, 1400, "ONE JOB PER CHANNEL", { align: "mid", size: 26, h: 46, outline: true }), C.queue - 0.15);
''')
FR["04-workers"] = dict(note="Each channel gets its own queue and its own workers: push, SMS, email.", body='''
          var qs = [["PUSH", 1080], ["SMS", 1230], ["EMAIL", 1380]].map(function (r) { return NT.tube(svg, 300, 700, r[1], 4, r[0]); });
          var ws = el("g", {}, svg);
          [1080, 1230, 1380].forEach(function (y) {
            K.arrow(ws, [710, y], [780, y]);
            K.server(ws, 850, y - 34, 56);
          });
          K.txt(ws, 850, 1490, "WORKERS", "lab-fg mid sm");
          K.pop(tl, qs[0], C.queue - 0.2);
          K.pop(tl, qs[1], C.queue);
          K.pop(tl, qs[2], C.queue + 0.2);
          K.pop(tl, ws, C.workers - 0.15);
''')
FR["05-providers"] = dict(note="Each worker calls its provider: Apple or Google for push, an SMS gateway, an email service.", body='''
          var ws = el("g", {}, svg);
          [1070, 1230, 1390].forEach(function (y) { K.server(ws, 200, y - 30, 50); });
          var pv = [["APPLE / GOOGLE PUSH", 1070, "apple"], ["SMS GATEWAY", 1230, "gateway"], ["EMAIL SERVICE", 1390, "email"]];
          pv.forEach(function (r) {
            var g = el("g", {}, svg);
            K.arrow(g, [270, r[1]], [440, r[1]]);
            K.card(g, 660, r[1], 400, 84, r[0], { lit: true, size: 26 });
            K.pop(tl, g, C[r[2]] - 0.2);
          });
          var ph = K.phone(svg, 960, 1230, null, 0.8);
          K.pop(tl, ph, C.email + 0.3);
''')
FR["06-isolate"] = dict(note="If SMS gets slow, only the SMS queue backs up. Push and email keep flowing.", body='''
          var qs = [["PUSH", 1080], ["SMS", 1230], ["EMAIL", 1380]].map(function (r) { return NT.tube(svg, 300, 760, r[1], 6, r[0]); });
          qs[0].boxes.slice(2).concat(qs[2].boxes.slice(2)).forEach(function (b) { b.setAttribute("opacity", "0.15"); });
          var slow = K.cross(svg, 840, 1230, 24);
          K.popIn(tl, slow, C.slow - 0.1);
          K.pop(tl, K.txt(svg, 530, 1300, "BACKED UP", "lab-fg mid sm"), C.backs - 0.15);
          var ok = el("g", {}, svg);
          K.check(ok, 840, 1080, 22);
          K.check(ok, 840, 1380, 22);
          K.pop(tl, ok, C.flowing - 0.2);
          K.pop(tl, G.pill(svg, 540, 1490, "ONE SLOW CHANNEL STAYS IN ITS LANE", { align: "mid", size: 24, h: 44, outline: true }), C.flowing + 0.2);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"three": "three", "notification": "notification", "push": "push", "sms": "sms",
                                  "email": "email", "one": "one"}, {}),
    ("f02-api", "02-api.html", {"service": "service", "notification": "notification", "api": "api", "who": "who",
                                "what": "what", "channels": "channels"}, {}),
    ("f03-enqueue", "03-enqueue.html", {"api": "api", "checks": "checks", "saves": "saves", "job": "job",
                                        "channel": "channel", "queue": "queue"}, {}),
    ("f04-workers", "04-workers.html", {"channel": "channel", "queue": "queue", "workers": "workers", "push": "push",
                                        "sms": "sms", "email": "email"}, {}),
    ("f05-providers", "05-providers.html", {"worker": "worker", "provider": "provider", "apple": "apple",
                                            "google": "google", "gateway": "gateway", "email": "email"}, {}),
    ("f06-isolate", "06-isolate.html", {"sms": "sms", "slow": "slow", "backs": "backs", "push": "push",
                                        "flowing": "flowing"}, {}),
    ("f07-recap", "07-recap.html", {"api": "api", "queue": "queue", "worker": "worker", "one": "one",
                                    "three": "three"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n46": "forty-six"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"three", "push", "sms", "email", "one"},
    {"one", "notification", "api", "who", "what", "channels"},
    {"checks", "saves", "job", "channel", "queue"},
    {"own", "queue", "workers"},
    {"provider", "apple", "google", "gateway", "email"},
    {"slow", "only", "backs", "flowing"},
    {"api", "queue", "channel", "worker", "provider", "one"},
    {"save", "follow", "part", "forty-six"},
]

EPISODE = "45"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["API", "QUEUE", "WORKER", "SEND", "ISOLATE"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["ONE API", "SAVE, THEN QUEUE", "A QUEUE PER CHANNEL", "THE PROVIDERS", "FAILURE STAYS PUT"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("api", 0), ("queue", 2), ("worker", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["ONE API", "ONE QUEUE PER CHANNEL", "ONE WORKER PER PROVIDER"], ["api", "queue", "worker"],
            "BUILD ONE, NOT THREE", "three")
write_close(EP, 46, "forty-six")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep45 templates written")
