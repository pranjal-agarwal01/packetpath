import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd82-vertical-horizontal"

# Vertical (scale up) vs horizontal (scale out), simplified. "Ten thousand users" is a scenario; "scale up first,
# then out" is shown as a common path, not a rule.
SCENE = KIT + r'''// Episode 82's picture: servers as wireframe cubes, one growing (up) or several behind a load balancer (out).
var VH = (function () {
  var el = G.el;
  // three small servers in a row centred on cx at y; returns the group and g.s (the three)
  function three(parent, cx, y, s, gap) {
    var g = el("g", {}, parent);
    g.s = [-1, 0, 1].map(function (k) { return K.server(g, cx + k * gap, y, s); });
    return g;
  }
  return { three: three };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): your app slows down at ten thousand users; buy a bigger server, or more servers.", body='''
          var top = G.pill(svg, 540, 1040, "10,000 USERS · SLOWING DOWN", { align: "mid", size: 28, h: 52, outline: true });
          var up = el("g", {}, svg);
          K.server(up, 280, 1200, 140);
          K.txt(up, 280, 1400, "BIGGER", "lab-fg mid");
          var more = el("g", {}, svg);
          VH.three(more, 790, 1250, 64, 135);
          K.txt(more, 790, 1400, "MORE", "lab-fg mid");
          K.txt(svg, 540, 1290, "OR", "lab mid");
          K.punch(tl, top, C.slows - 0.05, 1.05);
          K.punch(tl, up, C.bigger - 0.05, 1.05);
          K.punch(tl, more, C.more - 0.05, 1.05);
''')
FR["02-vertical"] = dict(note="Vertical: a bigger machine, more CPU and memory. No code changes.", body='''
          var s = el("g", {}, svg);
          K.server(s, 380, 1110, 170);
          tl.fromTo(s, { scale: 0.55, svgOrigin: "380 1300" }, { scale: 1, svgOrigin: "380 1300", duration: 0.7, ease: "power2.out" }, K.at(C.bigger - 0.2));
          var specs = el("g", {}, svg);
          K.txt(specs, 640, 1150, "+ CPU", "k-code");
          K.reveal(tl, specs, C.cpu - 0.15);
          var mem = K.txt(svg, 640, 1230, "+ MEMORY", "k-code");
          K.reveal(tl, mem, C.memory - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1440, "NO CODE CHANGES", { align: "mid", size: 30, h: 54 }), C.code - 0.12);
''')
FR["03-ceiling"] = dict(note="But there's a ceiling, and it's still one machine that can fail.", body='''
          K.server(svg, 540, 1225, 170);
          var ceil = el("g", {}, svg);
          el("path", { d: "M180 1070H900", class: "k-strike" }, ceil);
          K.txt(ceil, 540, 1045, "CEILING: THE BIGGEST MACHINE YOU CAN BUY", "lab-fg mid sm");
          K.reveal(tl, ceil, C.ceiling - 0.15);
          var x = el("g", {}, svg);
          K.cross(x, 700, 1320, 28);
          K.txt(x, 540, 1460, "ONE MACHINE, ONE FAILURE", "lab-fg mid");
          K.pop(tl, x, C.machine - 0.1);
''')
FR["04-horizontal"] = dict(note="Horizontal: more machines behind a load balancer, sharing the traffic.", body='''
          var srv = VH.three(svg, 540, 1240, 90, 250);
          K.pop(tl, srv, C.machines - 0.2);
          var lb = el("g", {}, svg);
          K.card(lb, 540, 1060, 320, 80, "LOAD BALANCER", { lit: true, size: 26 });
          K.pop(tl, lb, C.balancer - 0.2);
          var arr = el("g", {}, svg);
          [290, 540, 790].forEach(function (x) { K.arrow(arr, [540, 1102], [x, 1200], "ln"); });
          K.reveal(tl, arr, C.balancer);
          [290, 540, 790].forEach(function (x, k) {
            K.travel(tl, K.packet(svg, 18), [540, 1100], [x, 1200], C.sharing - 0.1 + k * 0.12, 0.5);
          });
''')
FR["05-tradeoff"] = dict(note="Far more room, and one can fail safely, but servers should be stateless.", body='''
          var srv = VH.three(svg, 540, 1140, 90, 250);
          K.reveal(tl, K.txt(svg, 540, 1030, "ADD MORE ANY TIME", "lab-fg mid"), C.room - 0.15);
          var x = K.cross(svg, 290, 1120, 26);
          K.fade(tl, srv.s[0], C.fail - 0.15, 1, 0.3, 0.3);
          K.popIn(tl, x, C.fail - 0.1);
          K.reveal(tl, K.txt(svg, 540, 1330, "ONE FAILS, THE OTHERS SERVE", "lab mid sm"), C.safely - 0.1);
          K.popIn(tl, G.pill(svg, 540, 1440, "KEEP SERVERS STATELESS", { align: "mid", size: 30, h: 54 }), C.stateless - 0.12);
''')
FR["06-path"] = dict(note="A common path: scale up first, then out when one box isn't enough.", body='''
          var a = el("g", {}, svg);
          K.server(a, 170, 1180, 70);
          K.txt(a, 170, 1360, "START", "lab mid sm");
          var b = el("g", {}, svg);
          K.server(b, 470, 1130, 130);
          K.txt(b, 470, 1360, "1. UP", "lab-fg mid");
          var a1 = K.arrow(svg, [240, 1220], [370, 1220]);
          K.drawArrow(tl, a1, C.up - 0.3, 0.3);
          K.pop(tl, b, C.up - 0.1);
          var c = el("g", {}, svg);
          VH.three(c, 830, 1200, 56, 100);
          K.txt(c, 830, 1360, "2. OUT", "lab-fg mid");
          var a2 = K.arrow(svg, [580, 1220], [700, 1220]);
          K.drawArrow(tl, a2, C.outw - 0.3, 0.3);
          K.pop(tl, c, C.outw - 0.1);
          K.popIn(tl, G.pill(svg, 540, 1460, "WHEN ONE BOX ISN'T ENOUGH", { align: "mid", size: 26, h: 48, outline: true }), C.enough - 0.15);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"slows": "slows", "thousand": "thousand", "bigger": "bigger",
                                  "more": "more"}, {}),
    ("f02-vertical", "02-vertical.html", {"vertical": "vertical", "bigger": "bigger", "cpu": "cpu",
                                          "memory": "memory", "code": "code"}, {}),
    ("f03-ceiling", "03-ceiling.html", {"ceiling": "ceiling", "one": "one", "machine": "machine",
                                        "fail": "fail"}, {}),
    ("f04-horizontal", "04-horizontal.html", {"horizontal": "horizontal", "machines": "machines",
                                              "balancer": "balancer", "sharing": "sharing"}, {}),
    ("f05-tradeoff", "05-tradeoff.html", {"room": "room", "fail": "fail", "safely": "safely",
                                          "stateless": "stateless"}, {}),
    ("f06-path", "06-path.html", {"common": "common", "up": "up", "firstw": "first", "outw": "out",
                                  "enough": "enough"}, {}),
    ("f07-recap", "07-recap.html", {"up": "up", "simpler": "simpler", "outw": "out", "further": "further"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "this", "follow": "follow",
                                    "n83": "eighty-three"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"slows", "ten", "thousand", "bigger", "more", "servers"},
    {"vertical", "bigger", "cpu", "memory", "no", "code"},
    {"ceiling", "one", "machine", "fail"},
    {"horizontal", "more", "machines", "load", "balancer", "sharing"},
    {"room", "fail", "safely", "stateless"},
    {"up", "first", "out", "enough"},
    {"up", "simpler", "out", "further"},
    {"save", "follow", "part", "eighty-three"},
]

EPISODE = "82"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["UP", "LIMIT", "OUT", "TRADE", "PATH"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["VERTICAL: SCALE UP", "THE CEILING", "HORIZONTAL: SCALE OUT", "THE TRADE-OFF", "A COMMON PATH"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("up", 0), ("out", 2)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["UP → SIMPLER", "OUT → GOES FURTHER"], ["up", "outw"],
            "START UP, THEN SCALE OUT", "further")
write_close(EP, 83, "eighty-three")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep82 templates written")
