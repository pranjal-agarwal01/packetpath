import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd38-leaderboard"

SCENE = KIT + r'''// Episode 38's picture: a leaderboard as rows of rank, player and score (made-up players). The SQL way is a table;
// the Redis way is a sorted set kept in score order in memory (ZINCRBY, ZREVRANGE, ZREVRANK: O(log N) each).
var LB = (function () {
  var el = G.el;
  // a rows card: each row is [left, right] text; returns g.rows
  function board(parent, x0, y0, w, rows, o) {
    o = o || {};
    var lh = o.lh || 54, g = el("g", {}, parent), h = 40 + rows.length * lh;
    el("rect", { x: x0, y: y0, width: w, height: h, rx: 14, class: o.dim ? "card" : "card-fg" }, g);
    g.rows = rows.map(function (r, i) {
      var y = y0 + 54 + i * lh, row = el("g", {}, g);
      K.txt(row, x0 + 30, y, r[0], r[2] || "k-code");
      K.txt(row, x0 + w - 30, y, r[1], (r[2] || "k-code") + " end");
      return row;
    });
    return g;
  }
  return { board: board };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): never rank a million players by counting rows.", body='''
          var b = LB.board(svg, 260, 1030, 560, [["#1  ana", "9,820"], ["#2  raj", "9,610"], ["#3  kim", "9,455"],
            ["...", ""], ["#?  you", "4,210"]]);
          var me = b.rows[4];
          K.txt(svg, 540, 1392, "1,000,000 PLAYERS", "lab-fg mid");
          var pill = G.pill(svg, 540, 1450, "NOT BY COUNTING ROWS", { align: "mid", size: 30, h: 54 });
          K.punch(tl, me, C.rank - 0.05, 1.06);
          K.punch(tl, pill, C.counting - 0.05, 1.06);
''')
FR["02-table"] = dict(note="First idea: a database table of scores. With an index on score, the top ten is quick.", body='''
          var t = LB.board(svg, 200, 1030, 680, [["player", "score", "k-code-d"], ["ana", "9820"], ["raj", "9610"], ["kim", "9455"]], { lh: 52 });
          var idx = G.pill(svg, 540, 1324, "INDEX ON score", { align: "mid", size: 26, h: 46, outline: true });
          K.pop(tl, idx, C.index - 0.15);
          var q = K.txt(svg, 540, 1400, "ORDER BY score DESC LIMIT 10", "k-code mid", 28);
          K.pop(tl, q, C.top - 0.2);
          var ok = el("g", {}, svg);
          K.check(ok, 430, 1452, 18);
          K.txt(ok, 462, 1462, "TOP 10: QUICK", "lab-fg");
          K.pop(tl, ok, C.quick - 0.15);
''')
FR["03-count"] = dict(note="But 'what's my rank?' means counting everyone above you, on every single request.", body='''
          var ask = G.bubble(svg, 150, 1060, "WHAT'S MY RANK?", { size: 28 });
          K.pop(tl, ask, C.whats - 0.15);
          var col = el("g", {}, svg);
          for (var i = 0; i < 6; i++) el("rect", { x: 180, y: 1130 + i * 46, width: 330, height: 34, rx: 6, class: "card" }, col);
          el("rect", { x: 180, y: 1130 + 6 * 46, width: 330, height: 34, rx: 6, class: "card-fg" }, col);
          K.txt(col, 345, 1130 + 6 * 46 + 25, "YOU", "lab-fg mid sm");
          var n = el("g", {}, svg);
          K.txt(n, 760, 1260, "COUNT(*)", "k-code mid");
          K.txt(n, 760, 1310, "WHERE score > yours", "k-code-d mid", 26);
          K.pop(tl, n, C.counting - 0.15);
          var sweep = el("rect", { x: 172, y: 1124, width: 346, height: 46, rx: 8, class: "lb-sweep" }, svg);
          tl.fromTo(sweep, { opacity: 0, y: 0 }, { opacity: 1, duration: 0.05 }, K.at(C.counting));
          tl.fromTo(sweep, { y: 0 }, { y: 5 * 46, duration: 1.0, ease: "none", immediateRender: false }, K.at(C.counting));
          tl.fromTo(sweep, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, K.at(C.counting + 1.0));
          K.pop(tl, G.pill(svg, 760, 1420, "ON EVERY REQUEST", { align: "mid", size: 26, h: 46 }), C.every - 0.15);
''')
FR["04-zset"] = dict(note="Instead, keep a sorted set in Redis. It holds every player in score order, in memory.", body='''
          K.txt(svg, 540, 1060, "REDIS SORTED SET", "lab-fg mid");
          var b = LB.board(svg, 300, 1090, 460, [["9820", "ana"], ["9610", "raj"], ["9455", "kim"], ["...", ""]], { lh: 52 });
          K.pop(tl, b, C.sorted - 0.15);
          var ord = el("g", {}, svg);
          K.arrow(ord, [815, 1130], [815, 1290]);
          K.txt(ord, 836, 1215, "BY SCORE", "lab-fg sm");
          K.pop(tl, ord, C.order - 0.15);
          K.pop(tl, G.pill(svg, 540, 1420, "IN MEMORY", { align: "mid", size: 30, h: 54 }), C.memory - 0.15);
''')
FR["05-cmds"] = dict(note="Adding points, the top ten, and any player's rank are each one fast command.", body='''
          [[C.points, "ZINCRBY board 50 ana", "ADD POINTS"], [C.top, "ZREVRANGE board 0 9", "TOP TEN"],
           [C.rank, "ZREVRANK board ana", "ANY RANK"]].forEach(function (r, k) {
            var g = el("g", {}, svg), y = 1080 + k * 110;
            K.txt(g, 160, y, r[2], "lab sm");
            K.txt(g, 160, y + 44, r[1], "k-code");
            K.pop(tl, g, r[0] - 0.2);
          });
          K.popIn(tl, G.pill(svg, 540, 1440, "O(log N) EACH: FAST", { align: "mid", size: 30, h: 54 }), C.fast - 0.15);
''')
FR["06-safe"] = dict(note="Still write scores to a database, so you can rebuild the set if Redis loses it.", body='''
          var game = K.server(svg, 200, 1220, 80, "GAME");
          var r = K.card(svg, 740, 1100, 300, 100, "REDIS", { lit: true });
          var d = el("g", {}, svg);
          K.db(d, 740, 1300, 80, 70, "DATABASE", true);
          var a1 = K.arrow(svg, [270, 1190], [580, 1110]), a2 = K.arrow(svg, [270, 1240], [650, 1320]);
          K.drawArrow(tl, a2, C.write - 0.15, 0.4);
          K.pop(tl, d, C.database - 0.25);
          var rb = el("g", {}, svg);
          K.arrow(rb, [850, 1280], [850, 1160]);
          K.txt(rb, 866, 1228, "REBUILD", "lab-fg sm");
          K.pop(tl, rb, C.rebuild - 0.15);
''')

CSS = '''
.lb-sweep { fill: none; stroke: #f2f2f0; stroke-width: 3; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"never": "never", "rank": "rank", "million": "million", "players": "players",
                                  "counting": "counting", "rows": "rows", "instead": "instead"}, {}),
    ("f02-table", "02-table.html", {"firstw": "first", "database": "database", "table": "table", "scores": "scores",
                                    "index": "index", "score": "score", "top": "top", "ten": "ten",
                                    "quick": "quick"}, {}),
    ("f03-count", "03-count.html", {"whats": "what's", "rank": "rank", "counting": "counting",
                                    "everyone": "everyone", "above": "above", "every": "every",
                                    "request": "request"}, {}),
    ("f04-zset", "04-zset.html", {"instead": "instead", "sorted": "sorted", "set": "set", "redis": "redis",
                                  "holds": "holds", "player": "player", "score": "score", "order": "order",
                                  "memory": "memory"}, {}),
    ("f05-cmds", "05-cmds.html", {"adding": "adding", "points": "points", "top": "top", "ten": "ten",
                                  "player": "player's", "rank": "rank", "fast": "fast", "command": "command"}, {}),
    ("f06-safe", "06-safe.html", {"still": "still", "write": "write", "scores": "scores", "database": "database",
                                  "rebuild": "rebuild", "set": "set", "redis": "redis", "loses": "loses"}, {}),
    ("f07-recap", "07-recap.html", {"sorted": "sorted", "ranks": "ranks", "database": "database",
                                    "safety": "safety", "counting": "counting", "million": "million"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n39": "thirty-nine"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"never", "rank", "million", "players", "counting", "rows"},
    {"database", "table", "index", "top", "ten", "quick"},
    {"rank", "counting", "everyone", "above", "every", "request"},
    {"sorted", "set", "redis", "order", "memory"},
    {"points", "top", "ten", "rank", "fast", "command"},
    {"write", "database", "rebuild", "redis", "loses"},
    {"sorted", "set", "ranks", "database", "safety", "counting"},
    {"save", "follow", "part", "thirty-nine"},
]

EPISODE = "38"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["TABLE", "COUNT", "ZSET", "FAST", "SAFE"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["A SQL TABLE", "WHAT'S MY RANK?", "REDIS SORTED SET", "ONE COMMAND EACH", "DATABASE TOO"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("ranks", 2), ("safety", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["SORTED SET → RANKS", "DATABASE → SAFETY"], ["ranks", "safety"], "NO COUNTING ROWS", "counting")
write_close(EP, 39, "thirty-nine")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS + CSS)
print("ep38 templates written")
