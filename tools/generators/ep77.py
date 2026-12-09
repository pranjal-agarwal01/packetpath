import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd77-video-call"

# WebRTC as webrtc.org and RFC 8489 (STUN) / RFC 8656 (TURN) describe it, simplified: signaling through the app's
# own server, a STUN server returning the public address, a direct peer-to-peer try, a TURN relay when that fails.
# Addresses on screen are documentation examples (192.168.x private, 203.0.113.x / 198.51.100.x public).
SCENE = KIT + r'''// Episode 77's picture: two laptops (you and them), a home router, small servers for signaling, STUN and TURN.
var VC = (function () {
  var el = G.el;
  // the two laptops on one row
  function pair(parent, y, dim) {
    return { a: K.laptop(parent, 220, y, "YOU", 0.9), b: K.laptop(parent, 860, y, "THEM", 0.9) };
  }
  // a home router: a flat box with two antennas
  function router(parent, cx, cy, label) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - 80, y: cy - 28, width: 160, height: 56, rx: 10, class: "card-fg" }, g);
    el("path", { d: "M" + (cx - 50) + " " + (cy - 28) + "V" + (cy - 70) + "M" + (cx + 50) + " " + (cy - 28) + "V" + (cy - 70), class: "ln-fg" }, g);
    [-40, -16, 8].forEach(function (d) { el("circle", { cx: cx + d, cy: cy, r: 5, class: "dotf" }, g); });
    if (label) K.txt(g, cx, cy + 74, label, "lab-fg mid");
    return g;
  }
  return { pair: pair, router: router };
})();
'''

SIMP = '''K.txt(svg, 930, 1478, "SIMPLIFIED", "lab end sm");'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): you join a video call; often your video goes straight to theirs, no server between.", body='''
          var p = VC.pair(svg, 1220);
          var line = K.seg(svg, [330, 1220], [750, 1220], "ln-fg");
          var srv = el("g", {}, svg);
          K.server(srv, 540, 1010, 70, null);
          K.cross(srv, 600, 1030, 20);
          var pp = G.pill(svg, 540, 1430, "STRAIGHT TO THEM", { align: "mid", size: 30, h: 54 });
          K.punch(tl, p.a, C.join - 0.05, 1.05);
          K.punch(tl, pp, C.straight - 0.05, 1.06);
          K.punch(tl, srv, C.server - 0.05, 1.08);
''')
FR["02-signal"] = dict(note="First, both apps swap connection details through the call's signaling server.", body='''
          var p = VC.pair(svg, 1320);
          var s = K.server(svg, 540, 1035, 80, "SIGNALING SERVER");
          K.pop(tl, s, C.signaling - 0.25);
          var ar = el("g", {}, svg);
          K.arrow(ar, [280, 1260], [440, 1175]);
          K.arrow(ar, [640, 1175], [800, 1260]);
          K.reveal(tl, ar, C.swap - 0.1, 0.35);
          K.popIn(tl, G.pill(svg, 540, 1300, "MY DETAILS", { align: "mid", size: 24, h: 42, outline: true }), C.details - 0.15);
''')
FR["03-nat"] = dict(note="But behind a home router, your laptop doesn't know its public address.", body='''
          var lp = K.laptop(svg, 200, 1180, "YOU", 0.8);
          K.txt(svg, 200, 1320, "192.168.1.5", "k-code-d mid", 26);
          var r = VC.router(svg, 540, 1200, "HOME ROUTER");
          K.pop(tl, r, C.router - 0.25);
          var cl = K.cloud(svg, 860, 1180, "INTERNET", 0.9);
          K.seg(svg, [300, 1200], [460, 1200], "ln");
          K.seg(svg, [620, 1200], [770, 1200], "ln");
          var q = el("g", {}, svg);
          K.qmark(q, 860, 1330, 26);
          K.txt(q, 860, 1410, "PUBLIC ADDRESS?", "lab-fg mid");
          K.pop(tl, q, C.public - 0.2);
''')
FR["04-stun"] = dict(note="A STUN server tells it: here's the address the internet sees.", body='''
          var lp = K.laptop(svg, 230, 1180, "YOU", 0.9);
          var s = K.server(svg, 830, 1060, 80, "STUN SERVER");
          K.pop(tl, s, C.stun - 0.25);
          var a1 = K.arrow(svg, [340, 1110], [720, 1110]);
          K.drawArrow(tl, a1, C.stun - 0.05, 0.35);
          var rep = el("g", {}, svg);
          K.arrow(rep, [720, 1230], [340, 1230]);
          G.pill(rep, 540, 1330, "YOU ARE 203.0.113.7", { align: "mid", size: 28, h: 52 });
          K.pop(tl, rep, C.address - 0.25);
          K.reveal(tl, K.txt(svg, 540, 1430, "THE ADDRESS THE INTERNET SEES", "lab-fg mid"), C.sees - 0.2);
''')
FR["05-p2p"] = dict(note="With those addresses, the two try to connect directly, peer to peer.", body='''
          var p = VC.pair(svg, 1170);
          var ad = el("g", {}, svg);
          K.txt(ad, 220, 1310, "203.0.113.7", "k-code-d mid", 26);
          K.txt(ad, 860, 1310, "198.51.100.4", "k-code-d mid", 26);
          K.pop(tl, ad, C.addresses - 0.2);
          var ar = K.arrow(svg, [330, 1170], [740, 1170]);
          K.drawArrow(tl, ar, C.connect - 0.1, 0.45);
          K.popIn(tl, G.pill(svg, 540, 1430, "PEER TO PEER", { align: "mid", size: 30, h: 54 }), C.peer - 0.12);
''')
FR["06-turn"] = dict(note="If firewalls block that, a TURN server relays the video between you.", body='''
          var p = VC.pair(svg, 1080);
          var wall = el("g", {}, svg);
          K.seg(wall, [330, 1080], [500, 1080], "ln-dim");
          el("rect", { x: 510, y: 1020, width: 40, height: 120, rx: 4, class: "card-fg" }, wall);
          K.txt(wall, 530, 1000, "FIREWALL", "lab mid sm");
          K.pop(tl, wall, C.firewalls - 0.2);
          var s = K.server(svg, 540, 1300, 80, "TURN SERVER");
          K.pop(tl, s, C.turn - 0.25);
          var rel = el("g", {}, svg);
          K.arrow(rel, [310, 1200], [465, 1300]);
          K.arrow(rel, [615, 1300], [770, 1200]);
          K.reveal(tl, rel, C.relays - 0.1, 0.35);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"join": "join", "video": "video", "call": "call", "straight": "straight",
                                  "server": "server"}, {}),
    ("f02-signal", "02-signal.html", {"swap": "swap", "connection": "connection", "details": "details",
                                      "signaling": "signaling", "server": "server"}, {}),
    ("f03-nat", "03-nat.html", {"router": "router", "laptop": "laptop", "public": "public", "address": "address"}, {}),
    ("f04-stun", "04-stun.html", {"stun": "stun", "server": "server", "address": "address", "internet": "internet",
                                  "sees": "sees"}, {}),
    ("f05-p2p", "05-p2p.html", {"addresses": "addresses", "connect": "connect", "directly": "directly", "peer": "peer"}, {}),
    ("f06-turn", "06-turn.html", {"firewalls": "firewalls", "block": "block", "turn": "turn", "relays": "relays",
                                  "video": "video"}, {}),
    ("f07-recap", "07-recap.html", {"direct": "direct", "relayed": "relayed", "webrtc": "webrtc"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "this", "follow": "follow", "n78": "seventy-eight"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"video", "call", "straight", "server"},
    {"swap", "connection", "details", "signaling", "server"},
    {"router", "public", "address"},
    {"stun", "server", "address", "internet"},
    {"connect", "directly", "peer"},
    {"firewalls", "block", "turn", "relays"},
    {"direct", "relayed", "webrtc"},
    {"save", "follow", "part", "seventy-eight"},
]

EPISODE = "77"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["SIGNAL", "NAT", "STUN", "P2P", "TURN"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["SWAP DETAILS", "THE ROUTER PROBLEM", "ASK A STUN SERVER", "CONNECT DIRECTLY", "RELAY VIA TURN"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("direct", 3), ("relayed", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["DIRECT WHEN IT CAN", "RELAYED WHEN IT MUST"], ["direct", "relayed"],
            "THAT IS WEBRTC", "webrtc")
write_close(EP, 78, "seventy-eight")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep77 templates written")
