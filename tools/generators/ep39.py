import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd39-spf-dkim-dmarc"

SCENE = KIT + r'''// Episode 39's picture (simplified, from RFC 7208, RFC 6376 and RFC 7489): an email that claims to be from a bank
// (bank.example, a reserved example domain), the bank's DNS records as cards of monospace lines, and the
// receiving server that checks them. 203.0.113.0/24 is a documentation address range.
var MA = (function () {
  var el = G.el;
  function rec(parent, x0, y0, w, name, value) {
    return K.sheet(parent, x0, y0, w, [{ t: name, c: "lab-fg" }, { t: value, c: "k-code sm" }], { lh: 46, pad: 24 });
  }
  function verdict(parent, x, y, text, good) {
    var g = el("g", {}, parent);
    if (good) K.check(g, x, y - 10, 18); else K.cross(g, x, y - 10, 18);
    K.txt(g, x + 34, y, text, "lab-fg");
    return g;
  }
  return { rec: rec, verdict: verdict };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): your inbox doesn't trust the From line; it checks three DNS records first.", body='''
          var mail = K.sheet(svg, 170, 1030, 740, [{ t: "From: alerts@bank.example" }, { t: "Subject: Verify your account", c: "k-code-d" }]);
          var q = K.qmark(svg, 870, 1080, 24);
          var chips = ["SPF", "DKIM", "DMARC"].map(function (t, k) {
            return G.pill(svg, 300 + k * 240, 1290, t, { align: "mid", size: 32, h: 60, outline: true });
          });
          K.txt(svg, 540, 1370, "3 DNS RECORDS", "lab-fg mid");
          var pill = G.pill(svg, 540, 1450, "CHECKED BEFORE YOUR INBOX", { align: "mid", size: 30, h: 54 });
          K.punch(tl, mail, C.from - 0.05, 1.03);
          K.punch(tl, q, C.trust - 0.05, 1.15);
          chips.forEach(function (c, k) { K.punch(tl, c, C.three - 0.05 + k * 0.1, 1.08); });
''')
FR["02-spf"] = dict(note="First, SPF: your bank lists in DNS which servers may send its mail.", body='''
          var r = MA.rec(svg, 170, 1030, 740, "SPF RECORD · bank.example", "v=spf1 ip4:203.0.113.0/24 -all");
          K.pop(tl, r.rows[1], C.lists - 0.15);
          var srv = el("g", {}, svg);
          [380, 540, 700].forEach(function (x) { K.server(srv, x, 1290, 64, null); });
          K.txt(srv, 540, 1430, "ALLOWED TO SEND", "lab-fg mid");
          K.pop(tl, srv, C.servers - 0.15);
''')
FR["03-ipcheck"] = dict(note="The receiving server checks the message came from one of those servers.", body='''
          var lines = el("g", {}, svg), mv = el("g", {}, svg);
          K.seg(lines, [300, 1160], [760, 1160], "ln-dim");
          K.envelope(svg, 220, 1160, 120, true);
          K.txt(svg, 220, 1250, "FROM 203.0.113.7", "lab-fg mid sm");
          var rcv = K.server(svg, 860, 1150, 90, "RECEIVER");
          K.light(tl, rcv, C.receiving - 0.1);
          var q = G.pill(svg, 540, 1350, "IN THE BANK'S LIST?", { align: "mid", size: 26, h: 46, outline: true });
          K.pop(tl, q, C.checks - 0.15);
          K.popIn(tl, MA.verdict(svg, 450, 1440, "YES: SPF PASSES", true), C.servers - 0.15);
''')
FR["04-dkim"] = dict(note="Second, DKIM: the bank's server signs each email, and the key to check it is in DNS.", body='''
          var mail = K.sheet(svg, 140, 1030, 520, [{ t: "From: alerts@bank.example", c: "k-code sm" }, { t: "Verify your account", c: "k-code-d sm" }], { lh: 44, pad: 24 });
          var sig = el("g", {}, svg);
          el("rect", { x: 140, y: 1170, width: 520, height: 64, rx: 10, class: "pill" }, sig);
          var st = K.txt(sig, 400, 1210, "SIGNED: d=bank.example", "pill-t mid");
          K.pop(tl, sig, C.signs - 0.15);
          var dns = el("g", {}, svg);
          K.card(dns, 820, 1150, 260, 200, null, { lit: true });
          K.txt(dns, 820, 1100, "DNS", "lab-fg mid");
          K.key(dns, 820, 1165, 1.1);
          K.txt(dns, 820, 1220, "PUBLIC KEY", "lab mid sm");
          K.pop(tl, dns, C.dns - 0.25);
          K.pop(tl, G.pill(svg, 540, 1380, "ANYONE CAN CHECK THE SIGNATURE", { align: "mid", size: 26, h: 46, outline: true }), C.check - 0.15);
''')
FR["05-valid"] = dict(note="A valid signature means the bank's domain signed it, and nobody changed it on the way.", body='''
          var seal = el("g", {}, svg);
          el("circle", { cx: 540, cy: 1140, r: 92, class: "card-fg" }, seal);
          K.txt(seal, 540, 1133, "VALID", "lab-fg mid");
          K.txt(seal, 540, 1168, "SIGNATURE", "lab mid sm");
          K.popIn(tl, seal, C.valid - 0.12);
          K.pop(tl, MA.verdict(svg, 290, 1300, "SIGNED BY bank.example", true), C.signed - 0.15);
          K.pop(tl, MA.verdict(svg, 290, 1390, "NOT CHANGED ON THE WAY", true), C.changed - 0.15);
''')
FR["06-dmarc"] = dict(note="Third, DMARC checks the From domain matches. If not, the bank's rule says spam folder, or reject.", body='''
          var r = MA.rec(svg, 170, 1030, 740, "DMARC RECORD · bank.example", "v=DMARC1; p=reject");
          K.pop(tl, r.rows[1], C.dmarc);
          var m = G.pill(svg, 540, 1250, "FROM DOMAIN MATCHES?", { align: "mid", size: 28, h: 50 });
          K.pop(tl, m, C.matches - 0.15);
          var sp = G.pill(svg, 360, 1370, "SPAM FOLDER", { align: "mid", size: 26, h: 46, outline: true });
          var rj = G.pill(svg, 720, 1370, "REJECT", { align: "mid", size: 26, h: 46, outline: true });
          K.txt(svg, 540, 1380, "or", "lab mid");
          K.pop(tl, sp, C.spam - 0.15);
          K.pop(tl, rj, C.reject - 0.15);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"inbox": "inbox", "trust": "trust", "from": "from", "line": "line",
                                  "checks": "checks", "three": "three", "dns": "dns", "records": "records"}, {}),
    ("f02-spf", "02-spf.html", {"firstw": "first", "spf": "spf", "bank": "bank", "lists": "lists", "dns": "dns",
                                "servers": "servers", "mail": "mail"}, {}),
    ("f03-ipcheck", "03-ipcheck.html", {"receiving": "receiving", "server": "server", "checks": "checks",
                                        "message": "message", "servers": "servers"}, {}),
    ("f04-dkim", "04-dkim.html", {"second": "second", "dkim": "dkim", "signs": "signs", "email": "email",
                                  "key": "key", "check": "check", "dns": "dns"}, {}),
    ("f05-valid", "05-valid.html", {"valid": "valid", "signature": "signature", "domain": "domain",
                                    "signed": "signed", "nobody": "nobody", "changed": "changed", "way": "way"}, {}),
    ("f06-dmarc", "06-dmarc.html", {"third": "third", "dmarc": "dmarc", "from": "from", "domain": "domain",
                                    "matches": "matches", "rule": "rule", "spam": "spam", "reject": "reject"}, {}),
    ("f07-recap", "07-recap.html", {"right": "right", "real": "real", "matching": "matching", "fake": "fake",
                                    "caught": "caught"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n40": "forty"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"inbox", "trust", "from", "three", "dns", "records"},
    {"spf", "lists", "dns", "servers"},
    {"receiving", "checks", "servers"},
    {"dkim", "signs", "key", "dns"},
    {"valid", "signature", "signed", "nobody", "changed"},
    {"dmarc", "from", "domain", "matches", "spam", "reject"},
    {"right", "server", "real", "signature", "matching", "from", "caught"},
    {"save", "follow", "part", "forty"},
]

EPISODE = "39"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["SPF", "CHECK", "DKIM", "VALID", "DMARC"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["SPF: ALLOWED SERVERS", "THE SERVER CHECK", "DKIM: A SIGNATURE", "VALID = UNCHANGED", "DMARC: THE RULE"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("right", 0), ("real", 2), ("matching", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["RIGHT SERVER", "REAL SIGNATURE", "MATCHING FROM"], ["right", "real", "matching"], "FAKE CAUGHT", "caught")
write_close(EP, 40, "forty")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep39 templates written")
