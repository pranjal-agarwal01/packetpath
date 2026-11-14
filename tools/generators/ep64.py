import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd64-webhooks"

# Facts follow Stripe's webhook docs (docs.stripe.com/webhooks). URLs, event names and IDs on screen are examples.
SCENE = KIT + r'''// Episode 64's picture: your app (a laptop) on the left, the provider (a cloud) on the right, calls as arrows.
var WH = (function () {
  var el = G.el;
  // the two ends, at fixed places so every panel lines up
  function ends(parent, appLabel) {
    K.laptop(parent, 190, 1100, appLabel || "YOUR APP", 0.9);
    K.cloud(parent, 880, 1110, "PROVIDER", 0.85);
  }
  return { ends: ends };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): don't call us, we'll call you; a webhook stops polling.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          WH.ends(top);
          var polls = el("g", {}, svg);
          [1040, 1080, 1120].forEach(function (y) { K.arrow(polls, [300, y], [760, y], "ln"); });
          K.txt(polls, 530, 1020, "IS IT DONE?", "lab mid sm");
          K.cross(svg, 530, 1080, 22);
          var hook = K.arrow(lines, [760, 1250], [300, 1250]);
          K.txt(svg, 530, 1230, "WE’LL CALL YOU", "lab-fg mid sm");
          var p = G.pill(svg, 540, 1400, "WEBHOOK", { align: "mid", size: 36, h: 62 });
          K.punch(tl, p, C.webhook - 0.05, 1.06);
          K.punch(tl, polls, C.polling - 0.05, 1.04);
''')
FR["02-poll"] = dict(note="Without one, your app keeps asking a payment provider: is it done yet? Most answers are no.", body='''
          var top = el("g", {}, svg);
          WH.ends(top);
          K.reveal(tl, K.txt(svg, 540, 1020, "POLLING", "lab-fg mid"), C.asking - 0.1);
          ["NO", "NO", "NO", "YES"].forEach(function (a, k) {
            var g = el("g", {}, svg), y = 1250 + k * 56;
            K.arrow(g, [300, y], [520, y], "ln");
            K.txt(g, 410, y - 12, "DONE?", "lab sm mid");
            K.txt(g, 640, y + 9, a, k < 3 ? "lab-fg mid" : "lab-fg mid");
            K.pop(tl, g, C.asking + k * 0.4);
          });
          K.pop(tl, G.pill(svg, 820, 1340, "MOSTLY NO", { align: "mid", size: 26, h: 46, outline: true }), C.no - 0.12);
''')
FR["03-register"] = dict(note="With a webhook, you register one URL of yours with the provider, just once.", body='''
          var top = el("g", {}, svg);
          WH.ends(top);
          var u = K.sheet(svg, 150, 1260, 780, [{ t: "WEBHOOK URL", c: "lab-fg" }, { t: "https://you.app/hooks/pay", c: "k-code" }], { lh: 50 });
          K.pop(tl, u, C.register - 0.15);
          var ar = K.arrow(svg, [540, 1250], [770, 1125]);
          K.drawArrow(tl, ar, C.provider - 0.2, 0.4);
          K.popIn(tl, G.pill(svg, 540, 1470, "REGISTERED ONCE", { align: "mid", size: 26, h: 46 }), C.once - 0.12);
''')
FR["04-event"] = dict(note="When something happens, like a payment succeeding, the provider sends a POST to that URL with the details.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          WH.ends(top);
          K.pop(tl, G.pill(svg, 815, 1270, "PAYMENT SUCCEEDED", { align: "mid", size: 22, h: 40, outline: true }), C.payment - 0.12);
          var ar = K.arrow(lines, [760, 1110], [300, 1110]);
          K.drawArrow(tl, ar, C.sends - 0.1, 0.5);
          K.reveal(tl, K.txt(svg, 530, 1090, "POST /hooks/pay", "lab-fg mid sm"), C.post - 0.1);
          var j = K.sheet(svg, 150, 1330, 560, [{ t: "{ type: payment.succeeded", c: "k-code" }, { t: "  amount, id … }", c: "k-code-d" }], { lh: 48 });
          K.pop(tl, j, C.details - 0.15);
''')
FR["05-verify"] = dict(note="Your endpoint checks the signature, so it knows the call is real, and replies 200 quickly.", body='''
          var s = K.sheet(svg, 180, 1030, 720, [{ t: "HEADER  signature: t=…,v1=…", c: "k-code-d" }], { lh: 50 });
          K.pop(tl, s, C.signature - 0.2);
          var ok = el("g", {}, svg);
          K.check(ok, 330, 1220, 24);
          K.txt(ok, 375, 1230, "SIGNED BY THE PROVIDER", "lab-fg");
          K.pop(tl, ok, C.real - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1380, "200 OK, QUICKLY", { align: "mid", size: 36, h: 62 }), C.replies - 0.1);
          K.reveal(tl, K.txt(svg, 540, 1470, "HEAVY WORK AFTER, NOT BEFORE", "lab mid sm"), C.quickly);
''')
FR["06-retry"] = dict(note="No reply? The provider retries later, so the same event can arrive twice. Process each event ID once.", body='''
          var a = K.card(svg, 380, 1070, 440, 80, null, { lit: true });
          K.txt(a, 380, 1081, "EVENT evt_42", "k-code mid");
          K.pop(tl, a, C.retries - 0.2);
          var b = K.card(svg, 380, 1180, 440, 80, null, { lit: true });
          K.txt(b, 380, 1191, "EVENT evt_42", "k-code mid");
          K.pop(tl, b, C.twice - 0.15);
          K.reveal(tl, K.txt(svg, 820, 1191, "AGAIN", "lab-fg mid"), C.twice);
          K.popIn(tl, K.cross(svg, 640, 1180, 20), C.process - 0.05);
          K.fade(tl, b, C.process, 1, 0.3, 0.4);
          K.pop(tl, G.pill(svg, 540, 1360, "SEEN THIS ID? SKIP IT", { align: "mid", size: 28, h: 50 }), C.id - 0.12);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"call": "call", "webhook": "webhook", "stops": "stops", "polling": "polling"}, {}),
    ("f02-poll", "02-poll.html", {"without": "without", "app": "app", "asking": "asking", "provider": "provider",
                                  "done": "done", "answers": "answers", "no": "no"}, {}),
    ("f03-register", "03-register.html", {"webhook": "webhook", "register": "register", "url": "url",
                                          "provider": "provider", "once": "once"}, {}),
    ("f04-event", "04-event.html", {"happens": "happens", "payment": "payment", "succeeding": "succeeding",
                                    "provider": "provider", "sends": "sends", "post": "post", "url": "url",
                                    "details": "details"}, {}),
    ("f05-verify", "05-verify.html", {"endpoint": "endpoint", "checks": "checks", "signature": "signature",
                                      "real": "real", "replies": "replies", "r200": "200", "quickly": "quickly"}, {}),
    ("f06-retry", "06-retry.html", {"reply": "reply", "retries": "retries", "same": "same", "twice": "twice",
                                    "process": "process", "id": "id", "once": "once"}, {}),
    ("f07-recap", "07-recap.html", {"polling": "polling", "asking": "asking", "webhook": "webhook",
                                    "calls": "calls", "happens": "happens", "call": "call"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n65": "sixty-five"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"call", "webhook", "polling"},
    {"asking", "done", "no"},
    {"webhook", "register", "url", "once"},
    {"payment", "post", "url", "details"},
    {"signature", "real", "200", "quickly"},
    {"retries", "twice", "id", "once"},
    {"polling", "asking", "webhook", "calls"},
    {"save", "follow", "part", "sixty-five"},
]

EPISODE = "64"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["POLL", "URL", "EVENT", "VERIFY", "RETRY"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["POLLING", "REGISTER A URL", "THE EVENT ARRIVES", "VERIFY AND REPLY", "RETRIES AND DUPLICATES"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("polling", 0), ("webhook", 1)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["POLLING: KEEP ASKING", "WEBHOOK: GET CALLED"], ["asking", "calls"],
            "WE WILL CALL YOU", "call")
write_close(EP, 65, "sixty-five")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep64 templates written")
