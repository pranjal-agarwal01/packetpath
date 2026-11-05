import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS, tighten_recap

EP = "sd32-email"

SCENE = KIT + r'''// Episode 32's picture (simplified): your laptop, your provider's outgoing server, DNS, your friend's mail server
// and your friend's phone. An envelope travels the hops: SMTP (RFC 5321), the MX lookup, IMAP (RFC 9051).
var EM = (function () {
  var el = G.el;
  // a small envelope on the move, drawn at the origin; place it with K.travel
  function letter(parent) {
    var g = el("g", { opacity: 0 }, parent);
    K.envelope(g, 0, 0, 64, true);
    return g;
  }
  function proto(parent, x, y, text) {
    return G.pill(parent, x, y, text, { align: "mid", size: 26, h: 46 });
  }
  return { letter: letter, proto: proto };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): your email never goes straight to your friend; it crosses at least two servers.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          K.seg(lines, [300, 1170], [420, 1080], "ln");
          K.seg(lines, [480, 1060], [600, 1060], "ln");
          K.seg(lines, [660, 1080], [780, 1170], "ln");
          var s1 = K.server(top, 450, 1040, 70, null), s2 = K.server(top, 630, 1040, 70, null);
          K.txt(top, 540, 1150, "2 SERVERS", "lab-fg mid");
          K.laptop(top, 220, 1260, "YOU", 0.8);
          K.phone(top, 870, 1250, "FRIEND", 0.8);
          K.seg(lines, [330, 1300], [800, 1300], "dash");
          var x = K.cross(svg, 565, 1300, 22);
          var pill = G.pill(svg, 540, 1450, "NEVER STRAIGHT THERE", { align: "mid", size: 30, h: 54 });
          K.punch(tl, x, C.never - 0.05, 1.2);
          K.punch(tl, s1, C.two - 0.05, 1.08);
          K.punch(tl, s2, C.two + 0.05, 1.08);
          K.punch(tl, pill, C.servers - 0.05, 1.05);
''')
FR["02-submit"] = dict(note="Your mail app hands it to your provider's outgoing server, using a protocol called SMTP.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), mv = el("g", {}, svg);
          K.seg(lines, [330, 1180], [760, 1180], "ln-dim");
          K.laptop(top, 230, 1170, "MAIL APP");
          var out = K.server(top, 850, 1150, 96, "OUTGOING");
          K.txt(top, 850, 1300, "YOUR PROVIDER", "lab mid sm");
          K.travel(tl, EM.letter(mv), [330, 1170], [760, 1170], C.hands - 0.1, 0.8);
          K.light(tl, out, C.outgoing - 0.1);
          K.pop(tl, EM.proto(svg, 540, 1420, "SMTP"), C.smtp - 0.15);
''')
FR["03-mx"] = dict(note="That server asks DNS for the MX record of your friend's domain: the address of its mail server.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          K.seg(lines, [300, 1170], [760, 1170], "ln-dim");
          K.server(top, 220, 1150, 90, "OUTGOING");
          var dns = K.server(top, 860, 1150, 90, "DNS");
          var q = G.bubble(svg, 330, 1060, "MX for example.com?", { size: 28 });
          K.pop(tl, q, C.mx - 0.2);
          K.light(tl, dns, C.domain - 0.1);
          var a = G.bubble(svg, 760, 1300, "mail.example.com", { size: 28, align: "end", tail: "right" });
          K.pop(tl, a, C.address - 0.15);
          K.pop(tl, G.pill(svg, 540, 1440, "MX = WHERE ITS MAIL GOES", { align: "mid", size: 26, h: 46, outline: true }), C.mail - 0.15);
''')
FR["04-relay"] = dict(note="Then it connects to that mail server and relays the message, with SMTP again.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), mv = el("g", {}, svg);
          var link = K.seg(lines, [300, 1170], [760, 1170], "ln-fg");
          K.server(top, 220, 1150, 90, "OUTGOING");
          var rcv = K.server(top, 860, 1150, 90, "THEIR SERVER");
          K.txt(top, 860, 1300, "mail.example.com", "k-code-d mid", 26);
          G.draw(tl, link, K.at(C.connects - 0.1), 0.4);
          K.travel(tl, EM.letter(mv), [300, 1170], [760, 1170], C.relays - 0.1, 0.8);
          K.light(tl, rcv, C.relays + 0.6);
          K.pop(tl, EM.proto(svg, 540, 1420, "SMTP AGAIN"), C.smtp - 0.15);
''')
FR["05-check"] = dict(note="The receiving server checks it for spam and fakes, then files it in the right mailbox.", body='''
          K.server(svg, 200, 1130, 84, "RECEIVER");
          K.envelope(svg, 420, 1120, 110, true);
          var chk = el("g", {}, svg);
          K.check(chk, 610, 1080, 18);
          K.txt(chk, 645, 1090, "SPAM?", "lab-fg");
          var fk = el("g", {}, svg);
          K.check(fk, 610, 1160, 18);
          K.txt(fk, 645, 1170, "FAKE?", "lab-fg");
          K.pop(tl, chk, C.spam - 0.15);
          K.pop(tl, fk, C.fakes - 0.15);
          var box = el("g", {}, svg);
          K.card(box, 540, 1360, 420, 120, null, { lit: true });
          K.txt(box, 540, 1350, "FRIEND'S MAILBOX", "lab-fg mid");
          K.envelope(box, 540, 1392, 60, false);
          K.pop(tl, box, C.mailbox - 0.2);
''')
FR["06-fetch"] = dict(note="Your friend's app then pulls it from that mailbox, often over IMAP.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), mv = el("g", {}, svg);
          K.seg(lines, [380, 1170], [780, 1170], "ln-dim");
          var box = K.card(top, 250, 1170, 260, 130, null, { lit: true });
          K.txt(top, 250, 1162, "MAILBOX", "lab-fg mid");
          K.envelope(top, 250, 1200, 50, false);
          K.phone(top, 870, 1170, "FRIEND'S APP");
          K.travel(tl, EM.letter(mv), [380, 1170], [800, 1170], C.pulls - 0.1, 0.8);
          K.pop(tl, EM.proto(svg, 540, 1420, "OFTEN IMAP"), C.imap - 0.2);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"email": "email", "never": "never", "straight": "straight", "friend": "friend",
                                  "crosses": "crosses", "two": "two", "servers": "servers"}, {}),
    ("f02-submit", "02-submit.html", {"mail": "mail", "app": "app", "hands": "hands", "provider": "provider's",
                                      "outgoing": "outgoing", "server": "server", "smtp": "smtp"}, {}),
    ("f03-mx", "03-mx.html", {"server": "server", "asks": "asks", "dns": "dns", "mx": "mx", "record": "record",
                              "domain": "domain", "address": "address", "mail": "mail"}, {}),
    ("f04-relay", "04-relay.html", {"connects": "connects", "mail": "mail", "server": "server", "relays": "relays",
                                    "message": "message", "smtp": "smtp"}, {}),
    ("f05-check", "05-check.html", {"receiving": "receiving", "server": "server", "checks": "checks", "spam": "spam",
                                    "fakes": "fakes", "files": "files", "mailbox": "mailbox"}, {}),
    ("f06-fetch", "06-fetch.html", {"friend": "friend's", "app": "app", "pulls": "pulls", "mailbox": "mailbox",
                                    "imap": "imap"}, {}),
    ("f07-recap", "07-recap.html", {"send": "send", "look": "look", "relay": "relay", "check": "check",
                                    "fetch": "fetch", "never": "never"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n33": "thirty-three"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"email", "never", "straight", "two", "servers"},
    {"mail", "provider's", "outgoing", "server", "smtp"},
    {"dns", "mx", "record", "domain", "address"},
    {"connects", "relays", "smtp"},
    {"checks", "spam", "fakes", "mailbox"},
    {"pulls", "mailbox", "imap"},
    {"send", "look", "relay", "check", "fetch", "never"},
    {"save", "follow", "part", "thirty-three"},
]

EPISODE = "32"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["SEND", "LOOKUP", "RELAY", "CHECK", "FETCH"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["SEND (SMTP)", "MX LOOKUP (DNS)", "RELAY (SMTP)", "SPAM CHECKS", "FETCH (IMAP)"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("send", 0), ("look", 1), ("relay", 2), ("check", 3), ("fetch", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["SEND", "LOOK UP", "RELAY", "CHECK", "FETCH"], ["send", "look", "relay", "check", "fetch"],
            "NEVER STRAIGHT TO THEM", "never")
tighten_recap(EPS, EP)
write_close(EP, 33, "thirty-three")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep32 templates written")
