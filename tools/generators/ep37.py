import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd37-proxies"

SCENE = KIT + r'''// Episode 37's picture: a proxy is a white card in the middle of a row. Forward proxy: your laptops on the left,
// the internet on the right. Reverse proxy: you on the left, the site's servers on the right.
var PX = (function () {
  var el = G.el;
  function proxy(parent, cx, cy, label, w) {
    var g = K.card(parent, cx, cy, w || 220, 96, null, { lit: true });
    K.txt(g, cx, cy + 10, label, "lab-fg mid");
    return g;
  }
  function chip(parent, x, y, text) {
    return G.pill(parent, x, y, text, { align: "mid", size: 24, h: 44, outline: true });
  }
  return { proxy: proxy, chip: chip };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): forward or reverse proxy? One question tells you which.", body='''
          var lines = el("g", {}, svg);
          K.laptop(svg, 190, 1110, null, 0.7);
          var a = PX.proxy(svg, 540, 1110, "PROXY ?", 200);
          K.cloud(svg, 880, 1110, null, 0.7);
          K.arrow(lines, [270, 1110], [430, 1110], "ln");
          K.arrow(lines, [650, 1110], [800, 1110], "ln");
          K.cloud(svg, 200, 1310, null, 0.7);
          var b = PX.proxy(svg, 540, 1310, "PROXY ?", 200);
          K.server(svg, 880, 1300, 70, null);
          K.arrow(lines, [280, 1310], [430, 1310], "ln");
          K.arrow(lines, [650, 1310], [810, 1310], "ln");
          var q = G.pill(svg, 540, 1450, "ONE QUESTION TELLS YOU WHICH", { align: "mid", size: 30, h: 54 });
          K.punch(tl, a, C.forward - 0.05, 1.06);
          K.punch(tl, b, C.reverse - 0.05, 1.06);
          K.punch(tl, q, C.question - 0.05, 1.05);
''')
FR["02-fwd"] = dict(note="A forward proxy sits in front of clients, like every laptop on an office network.", body='''
          var lines = el("g", {}, svg);
          var office = el("rect", { x: 110, y: 1030, width: 330, height: 400, rx: 18, class: "k-dash" }, svg);
          office.setAttribute("style", "fill: none");
          [1110, 1230, 1350].forEach(function (y) { K.laptop(svg, 275, y, null, 0.6); });
          [1110, 1230, 1350].forEach(function (y) { K.seg(lines, [345, y], [520, 1230], "ln"); });
          var px = PX.proxy(svg, 680, 1230, "FORWARD PROXY", 310);
          K.pop(tl, px, C.proxy - 0.15);
          K.pop(tl, K.txt(svg, 680, 1320, "IN FRONT OF CLIENTS", "lab-fg mid sm"), C.clients - 0.15);
          K.pop(tl, K.txt(svg, 275, 1470, "OFFICE NETWORK", "lab-fg mid"), C.office - 0.15);
''')
FR["03-out"] = dict(note="Your request goes to it first, and it goes out to the website for you.", body='''
          var lines = el("g", {}, svg), mv = el("g", {}, svg);
          K.seg(lines, [290, 1180], [430, 1180], "ln");
          K.seg(lines, [650, 1180], [790, 1180], "ln");
          K.laptop(svg, 200, 1170, "YOU", 0.8);
          PX.proxy(svg, 540, 1180, "PROXY");
          var site = K.browser(svg, 880, 1180, 170, 130, "WEBSITE");
          K.travel(tl, K.packet(mv), [290, 1150], [430, 1150], C.firstw - 0.2, 0.45);
          K.travel(tl, K.packet(mv), [650, 1150], [790, 1150], C.outw - 0.1, 0.45);
          K.pop(tl, G.pill(svg, 540, 1400, "IT GOES OUT FOR YOU", { align: "mid", size: 30, h: 54 }), C.you - 0.2);
''')
FR["04-sees"] = dict(note="The website only talks to the proxy, which can also block sites and cache pages.", body='''
          var lines = el("g", {}, svg);
          K.seg(lines, [270, 1190], [410, 1190], "ln");
          K.seg(lines, [630, 1190], [790, 1190], "ln-fg");
          K.laptop(svg, 180, 1180, "YOU", 0.8);
          PX.proxy(svg, 520, 1190, "PROXY");
          K.browser(svg, 880, 1190, 170, 130, "WEBSITE");
          var direct = el("g", {}, svg);
          K.seg(direct, [200, 1090], [870, 1090], "dash");
          K.cross(direct, 535, 1090, 18);
          K.pop(tl, direct, C.only - 0.15);
          K.pop(tl, K.txt(svg, 880, 1336, "SEES: PROXY", "lab-fg mid sm"), C.proxy - 0.15);
          var bl = el("g", {}, svg);
          PX.chip(bl, 340, 1430, "BLOCK SITES");
          K.cross(bl, 490, 1430, 16);
          K.pop(tl, bl, C.block - 0.15);
          K.pop(tl, PX.chip(svg, 720, 1430, "CACHE PAGES"), C.cache - 0.15);
''')
FR["05-rev"] = dict(note="A reverse proxy sits in front of servers. You connect to it, and it picks a server.", body='''
          var lines = el("g", {}, svg);
          var px = PX.proxy(svg, 530, 1230, "REVERSE PROXY", 310);
          var ys = [1090, 1230, 1370];
          var srv = ys.map(function (y) { return K.server(svg, 890, y - 10, 70, null); });
          ys.forEach(function (y) { K.seg(lines, [685, 1230], [830, y], "ln"); });
          var picked = K.seg(lines, [685, 1230], [830, ys[1]], "ln-fg");
          K.laptop(svg, 160, 1220, "YOU", 0.7);
          var a = K.arrow(svg, [240, 1230], [366, 1230]);
          K.pop(tl, px, C.reverse - 0.15);
          K.drawArrow(tl, a, C.connect - 0.15, 0.35);
          K.light(tl, srv[1], C.picks - 0.1);
          K.reveal(tl, picked, C.picks - 0.1);
          K.pop(tl, G.pill(svg, 530, 1340, "IT PICKS A SERVER", { align: "mid", size: 24, h: 44, outline: true }), C.picks);
''')
FR["06-hides"] = dict(note="It balances load, handles HTTPS and caching, and you never see the servers behind it.", body='''
          var lines = el("g", {}, svg);
          var px = PX.proxy(svg, 460, 1150, "REVERSE PROXY", 310);
          var back = el("g", {}, svg);
          [1050, 1150, 1250].forEach(function (y) { K.server(back, 870, y - 8, 60, null); });
          [1050, 1150, 1250].forEach(function (y) { K.seg(lines, [615, 1150], [822, y], "ln-dim"); });
          [[C.balances, "LOAD BALANCING", 250], [C.https, "HTTPS", 480], [C.caching, "CACHING", 690]].forEach(function (r) {
            K.pop(tl, PX.chip(svg, r[2], 1330, r[1]), r[0] - 0.15);
          });
          K.fade(tl, back, C.never - 0.1, 1, 0.25, 0.4);
          K.pop(tl, K.txt(svg, 870, 1350, "HIDDEN", "lab-fg mid"), C.never);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"forward": "forward", "reverse": "reverse", "proxy": "proxy", "mix": "mix",
                                  "question": "question"}, {}),
    ("f02-fwd", "02-fwd.html", {"forward": "forward", "proxy": "proxy", "front": "front", "clients": "clients",
                                "laptop": "laptop", "office": "office", "network": "network"}, {}),
    ("f03-out", "03-out.html", {"request": "request", "firstw": "first", "goes": "goes", "outw": "out",
                                "website": "website", "you": "you"}, {}),
    ("f04-sees", "04-sees.html", {"website": "website", "only": "only", "talks": "talks", "proxy": "proxy",
                                  "block": "block", "sites": "sites", "cache": "cache", "pages": "pages"}, {}),
    ("f05-rev", "05-rev.html", {"reverse": "reverse", "proxy": "proxy", "front": "front", "servers": "servers",
                                "connect": "connect", "picks": "picks", "server": "server"}, {}),
    ("f06-hides", "06-hides.html", {"balances": "balances", "load": "load", "https": "https", "caching": "caching",
                                    "never": "never", "servers": "servers", "behind": "behind"}, {}),
    ("f07-recap", "07-recap.html", {"ask": "ask", "who": "who", "forward": "forward", "clients": "clients",
                                    "reverse": "reverse", "servers": "servers"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n38": "thirty-eight"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"forward", "reverse", "proxy", "mix", "question"},
    {"forward", "proxy", "front", "clients", "office"},
    {"request", "first", "out", "website", "you"},
    {"website", "only", "proxy", "block", "cache"},
    {"reverse", "proxy", "servers", "connect", "picks"},
    {"balances", "load", "https", "caching", "never", "servers"},
    {"who", "work", "forward", "clients", "reverse", "servers"},
    {"save", "follow", "part", "thirty-eight"},
]

EPISODE = "37"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["FWD", "OUT", "BLOCK", "REV", "HIDE"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["FORWARD PROXY", "GOES OUT FOR YOU", "BLOCK + CACHE", "REVERSE PROXY", "BALANCE + HIDE"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("forward", 0), ("reverse", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["FORWARD → THE CLIENTS", "REVERSE → THE SERVERS"], ["forward", "reverse"], "WHO DOES IT WORK FOR?", "servers")
write_close(EP, 38, "thirty-eight")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep37 templates written")
