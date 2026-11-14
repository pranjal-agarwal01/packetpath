import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS, tighten_recap

EP = "sd41-month-recap"

# A recap of Episodes 01-40: five ideas, one small picture each, all from earlier episodes (nothing new claimed).
SCENE = KIT + r'''// Episode 41's pictures: five numbered tiles for the cover, and a queue drawn as a tube of small boxes.
var RC = (function () {
  var el = G.el;
  // a square tile with a big number and a label under it
  function tile(parent, cx, cy, n, label, lit) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - 70, y: cy - 70, width: 140, height: 140, rx: 16, class: lit ? "card-fg" : "card" }, g);
    K.txt(g, cx, cy + 20, String(n), lit ? "k-num" : "k-num-d");
    K.txt(g, cx, cy + 118, label, lit ? "lab-fg mid sm" : "lab mid sm");
    return g;
  }
  // a horizontal tube from x0 to x1 holding n boxes
  function tube(parent, x0, x1, y, n) {
    var g = el("g", {}, parent), out = [];
    el("rect", { x: x0, y: y - 46, width: x1 - x0, height: 92, rx: 46, class: "card" }, g);
    var step = (x1 - x0 - 60) / n;
    for (var i = 0; i < n; i++) {
      var b = el("rect", { x: x0 + 30 + i * step + 6, y: y - 24, width: step - 12, height: 48, rx: 6, class: "card-fg" }, g);
      out.push(b);
    }
    g.boxes = out;
    return g;
  }
  return { tile: tile, tube: tube };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): five ideas for a design interview, one month in one minute.", body='''
          var top = G.pill(svg, 540, 1050, "5 IDEAS · 1 MONTH · 1 MINUTE", { align: "mid", size: 28, h: 52 });
          var row = el("g", {}, svg);
          [["DNS", 1], ["BALANCE", 2], ["CACHE", 3], ["QUEUE", 4], ["SHARD", 5]].forEach(function (r, i) {
            RC.tile(row, 180 + i * 180, 1210, r[1], r[0], true);
          });
          K.txt(svg, 540, 1440, "BEFORE YOUR DESIGN INTERVIEW", "lab-fg mid");
          K.punch(tl, row, C.five - 0.05, 1.05);
          K.punch(tl, top, C.month - 0.05, 1.06);
''')
FR["02-dns"] = dict(note="One: DNS turns a name like google.com into an address your computer can reach.", body='''
          var name = G.pill(svg, 230, 1100, "google.com", { align: "mid", size: 30, h: 56, outline: true });
          var a1 = K.arrow(svg, [380, 1100], [460, 1100]);
          var dns = K.cloud(svg, 580, 1110, "DNS", 0.9);
          var a2 = K.arrow(svg, [690, 1100], [745, 1100]);
          var ip = el("g", {}, svg);
          K.card(ip, 870, 1100, 230, 70, "203.0.113.7", { lit: true, size: 24, cls: "k-code mid" });
          K.txt(ip, 870, 1175, "EXAMPLE ADDRESS", "lab mid sm");
          K.pop(tl, name, C.name - 0.15);
          K.drawArrow(tl, a1, C.dns - 0.2);
          K.pop(tl, dns, C.dns - 0.15);
          K.drawArrow(tl, a2, C.address - 0.3);
          K.pop(tl, ip, C.address - 0.15);
          var pc = K.laptop(svg, 540, 1360, "YOUR COMPUTER CAN REACH IT", 0.8);
          K.pop(tl, pc, C.computer - 0.15);
''')
FR["03-lb"] = dict(note="Two: a load balancer spreads requests across many servers, so no single one drowns.", body='''
          var lb = K.card(svg, 400, 1230, 200, 90, "BALANCER", { lit: true, size: 26 });
          var ins = el("g", {}, svg);
          [1150, 1230, 1310].forEach(function (y) { K.arrow(ins, [140, y], [295, 1230]); });
          K.txt(ins, 170, 1400, "REQUESTS", "lab-fg mid sm");
          var outs = el("g", {}, svg), srv = el("g", {}, svg);
          [1080, 1230, 1380].forEach(function (y) {
            K.arrow(outs, [505, 1230], [700, y]);
            K.server(srv, 800, y - 40, 70);
          });
          K.pop(tl, lb, C.load - 0.15);
          K.pop(tl, ins, C.requests - 0.2);
          K.pop(tl, srv, C.many - 0.2);
          K.reveal(tl, outs, C.spreads - 0.1, 0.4);
          K.pop(tl, G.pill(svg, 540, 1500, "NO SINGLE SERVER DROWNS", { align: "mid", size: 26, h: 46, outline: true }), C.single - 0.15);
''')
FR["04-cache"] = dict(note="Three: a cache keeps popular answers close, so the second request is faster.", body='''
          var br = K.browser(svg, 210, 1200, 220, 150, "YOU");
          var ca = K.card(svg, 540, 1200, 180, 110, "CACHE", { lit: true, size: 30 });
          var db = K.db(svg, 860, 1140, 80, 110, "DATABASE");
          var a1 = K.arrow(svg, [325, 1200], [445, 1200]);
          var a2 = K.arrow(svg, [635, 1200], [775, 1200], "ln");
          K.pop(tl, ca, C.cache - 0.15);
          K.drawArrow(tl, a1, C.popular - 0.2);
          K.pop(tl, K.txt(svg, 540, 1290, "POPULAR ANSWERS, CLOSE", "lab-fg mid sm"), C.close - 0.2);
          var row = el("g", {}, svg);
          K.txt(row, 330, 1420, "1ST REQUEST: SLOW", "lab mid");
          K.pop(tl, row, C.popular + 0.2);
          K.popIn(tl, G.pill(svg, 760, 1412, "2ND: FAST", { align: "mid", size: 30, h: 56 }), C.second - 0.1);
''')
FR["05-queue"] = dict(note="Four: a queue lets one service hand off work and move on, instead of waiting.", body='''
          var a = K.card(svg, 190, 1180, 200, 100, "SERVICE A", { lit: true, size: 26 });
          var q = RC.tube(svg, 330, 750, 1180, 5);
          var b = K.card(svg, 890, 1180, 200, 100, "SERVICE B", { size: 26 });
          K.txt(svg, 540, 1270, "QUEUE", "lab-fg mid");
          K.pop(tl, q, C.queue - 0.15);
          q.boxes.forEach(function (bx, i) { K.fade(tl, bx, C.hand - 0.1 + i * 0.12, 0.15, 1, 0.25); });
          var mv = el("g", {}, svg);
          K.check(mv, 140, 1400, 22);
          K.txt(mv, 180, 1410, "A MOVES ON", "lab-fg");
          K.pop(tl, mv, C.move - 0.15);
          var nw = el("g", {}, svg);
          K.cross(nw, 640, 1400, 22);
          K.txt(nw, 680, 1410, "NO WAITING", "lab-fg");
          K.pop(tl, nw, C.waiting - 0.2);
''')
FR["06-shard"] = dict(note="Five: sharding splits your data across machines. Replication copies it, so one dead machine doesn't take it offline.", body='''
          var s1 = K.db(svg, 300, 1060, 90, 100, "SHARD A-M", true);
          var s2 = K.db(svg, 780, 1060, 90, 100, "SHARD N-Z", true);
          K.pop(tl, s1, C.splits - 0.15);
          K.pop(tl, s2, C.machines - 0.2);
          var reps = el("g", {}, svg);
          K.db(reps, 300, 1300, 70, 70, "COPY");
          K.db(reps, 780, 1300, 70, 70, "COPY");
          K.pop(tl, reps, C.copies - 0.2);
          var x = K.cross(svg, 300, 1110, 26);
          K.popIn(tl, x, C.dead - 0.1);
          K.pop(tl, G.pill(svg, 540, 1500, "STILL ONLINE", { align: "mid", size: 28, h: 50 }), C.offline - 0.15);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"interview": "interview", "five": "five", "ideas": "ideas", "month": "month",
                                  "minute": "minute"}, {}),
    ("f02-dns", "02-dns.html", {"dns": "dns", "name": "name", "google": "google.com", "address": "address",
                                "computer": "computer", "reach": "reach"}, {}),
    ("f03-lb", "03-lb.html", {"load": "load", "balancer": "balancer", "spreads": "spreads", "requests": "requests",
                              "many": "many", "servers": "servers", "single": "single", "drowns": "drowns"}, {}),
    ("f04-cache", "04-cache.html", {"cache": "cache", "popular": "popular", "answers": "answers", "close": "close",
                                    "second": "second", "request": "request", "faster": "faster"}, {}),
    ("f05-queue", "05-queue.html", {"queue": "queue", "service": "service", "hand": "hand", "work": "work",
                                    "move": "move", "waiting": "waiting"}, {}),
    ("f06-shard", "06-shard.html", {"sharding": "sharding", "splits": "splits", "data": "data",
                                    "machines": "machines", "replication": "replication", "copies": "copies",
                                    "dead": "dead", "offline": "offline"}, {}),
    ("f07-recap", "07-recap.html", {"find": "find", "spread": "spread", "cache": "cache", "queue": "queue",
                                    "split": "split", "designs": "designs"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n42": "forty-two"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"interview", "five", "ideas", "month", "minute"},
    {"dns", "name", "address", "reach"},
    {"load", "balancer", "spreads", "many", "servers", "drowns"},
    {"cache", "popular", "close", "second", "faster"},
    {"queue", "hand", "work", "move", "waiting"},
    {"sharding", "splits", "replication", "copies", "offline"},
    {"find", "spread", "cache", "queue", "split", "five", "ideas"},
    {"save", "follow", "part", "forty-two"},
]

EPISODE = "41"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["DNS", "SPREAD", "CACHE", "QUEUE", "SPLIT"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["DNS", "LOAD BALANCER", "CACHE", "QUEUE", "SHARDS + REPLICAS"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("find", 0), ("spread", 1), ("cache", 2), ("queue", 3), ("split", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["FIND IT", "SPREAD IT", "CACHE IT", "QUEUE IT", "SPLIT IT"],
            ["find", "spread", "cache", "queue", "split"], "FIVE IDEAS, MOST DESIGNS", "designs")
tighten_recap(EPS, EP)
write_close(EP, 42, "forty-two")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep41 templates written")
