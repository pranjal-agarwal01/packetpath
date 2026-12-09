import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd81-git-push"

# Pro Git, chapter 10 "Git Internals" (objects, references, packfiles, transfer protocols), simplified. Hashes on
# screen are shortened placeholders, labelled as examples; a non-fast-forward push is rejected by default.
SCENE = KIT + r'''// Episode 81's picture: your laptop and the server (GitHub), git objects as small squares, a packfile as a box,
// and a branch as a row of commit dots with a "main" tag.
var GP = (function () {
  var el = G.el;
  // a column of object squares from (x, y0); lit[i] false draws a dashed, missing one; returns the group, g.sq the squares
  function objs(parent, x, y0, lit) {
    var g = el("g", {}, parent);
    g.sq = lit.map(function (on, i) {
      return el("rect", { x: x - 30, y: y0 + i * 72, width: 60, height: 56, rx: 8, class: on ? "card-fg" : "k-dash" }, g);
    });
    return g;
  }
  // commit dots along y from x0, step dx; returns {g, x: [..]}
  function commits(parent, x0, y, n, dx, dimFrom) {
    var g = el("g", {}, parent), xs = [];
    for (var i = 0; i < n; i++) {
      var x = x0 + i * dx;
      xs.push(x);
      if (i > 0) K.seg(g, [x - dx + 22, y], [x - 22, y], "ln");
      el("circle", { cx: x, cy: y, r: 20, class: i >= dimFrom ? "fg" : "ring" }, g);
    }
    return { g: g, x: xs };
  }
  // the branch tag: a small pill pointing down at x
  function tag(parent, x, y) {
    var g = el("g", {}, parent);
    G.pill(g, x, y, "main", { align: "mid", size: 26, h: 44 });
    el("path", { d: "M" + x + " " + (y + 24) + "V" + (y + 52), class: "ln-fg" }, g);
    return g;
  }
  return { objs: objs, commits: commits, tag: tag };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): you type git push, and your work is on GitHub; five things just happened.", body='''
          var cmd = K.sheet(svg, 290, 1000, 500, [{ t: "$ git push", c: "k-code" }], { lh: 52 });
          K.laptop(svg, 230, 1250, "YOUR LAPTOP");
          K.cloud(svg, 850, 1240, "GITHUB", 0.9);
          K.arrow(svg, [360, 1250], [720, 1250], "ln-fg");
          var p = G.pill(svg, 540, 1450, "5 THINGS JUST HAPPENED", { align: "mid", size: 30, h: 56 });
          K.punch(tl, cmd, C.push - 0.05, 1.06);
          K.punch(tl, p, C.five - 0.05, 1.06);
''')
FR["02-objects"] = dict(note="Your commits, folders and files are objects, each named by a hash of its content.", body='''
          [[C.commits, "COMMIT", "9f2c1e…"], [C.folders, "TREE (FOLDER)", "4b8a07…"], [C.files, "BLOB (FILE)", "d1c5aa…"]].forEach(function (r, k) {
            var g = el("g", {}, svg), y = 1080 + k * 110;
            el("rect", { x: 160, y: y - 44, width: 760, height: 88, rx: 14, class: "card-fg" }, g);
            K.txt(g, 200, y + 10, r[1], "lab-fg");
            K.txt(g, 880, y + 10, r[2], "k-code-d end");
            K.pop(tl, g, r[0] - 0.15);
          });
          K.pop(tl, G.pill(svg, 540, 1440, "NAME = HASH OF ITS CONTENT", { align: "mid", size: 28, h: 52 }), C.hash - 0.12);
''')
FR["03-ask"] = dict(note="Git asks the server which commit each branch points to.", body='''
          K.laptop(svg, 200, 1130, "YOU", 0.8);
          K.server(svg, 880, 1080, 100, "SERVER");
          var q = el("g", {}, svg);
          K.arrow(q, [320, 1110], [790, 1110], "ln-fg");
          K.txt(q, 555, 1085, "WHICH COMMITS?", "lab-fg mid sm");
          K.pop(tl, q, C.asks - 0.15);
          var r = K.sheet(svg, 300, 1300, 480, [{ t: "main → 7c41d0…", c: "k-code" }], { lh: 52 });
          K.pop(tl, r, C.branch - 0.15);
          K.reveal(tl, K.txt(svg, 540, 1440, "EACH BRANCH POINTS TO ONE COMMIT", "lab mid sm"), C.points - 0.1);
''')
FR["04-missing"] = dict(note="It works out which objects the server is missing.", body='''
          var mine = el("g", {}, svg);
          K.txt(mine, 330, 1030, "YOURS", "lab-fg mid");
          GP.objs(mine, 330, 1070, [true, true, true, true, true]);
          K.pop(tl, mine, C.works - 0.2);
          var theirs = el("g", {}, svg);
          K.txt(theirs, 750, 1030, "SERVER", "lab-fg mid");
          GP.objs(theirs, 750, 1070, [true, true, true, false, false]);
          K.pop(tl, theirs, C.server - 0.15);
          var m = el("g", {}, svg);
          el("path", { d: "M380 1314H700M380 1386H700", class: "dash" }, m);
          G.pill(m, 540, 1460, "2 MISSING", { align: "mid", size: 30, h: 54 });
          K.pop(tl, m, C.missing - 0.12);
''')
FR["05-pack"] = dict(note="It compresses just those into one packfile, and sends it.", body='''
          var two = GP.objs(svg, 220, 1110, [true, true]);
          K.pop(tl, two, C.compresses - 0.3);
          var pk = el("g", {}, svg);
          K.card(pk, 480, 1150, 170, 150, null, { lit: true });
          el("path", { d: "M420 1110H540M420 1150H540M420 1190H510", class: "ln" }, pk);
          K.txt(pk, 480, 1280, "PACKFILE", "lab-fg mid");
          K.pop(tl, pk, C.packfile - 0.2);
          K.fade(tl, two, C.packfile - 0.1, 1, 0.3, 0.3);
          K.cloud(svg, 870, 1150, "SERVER", 0.8);
          var a = K.arrow(svg, [590, 1150], [760, 1150]);
          K.drawArrow(tl, a, C.sends - 0.15, 0.4);
          K.reveal(tl, K.txt(svg, 540, 1420, "ONLY WHAT IS MISSING", "lab mid sm"), C.packfile + 0.3);
''')
FR["06-update"] = dict(note="Then the server moves its branch to your commit, if yours builds on its latest.", body='''
          var c = GP.commits(svg, 180, 1220, 5, 180, 3);
          var t = GP.tag(svg, 540, 1120);
          K.pop(tl, t, C.branch - 0.15);
          tl.fromTo(t, { x: 0 }, { x: 360, duration: 0.6, ease: "power2.inOut", immediateRender: false }, K.at(C.commit - 0.2));
          K.reveal(tl, K.txt(svg, 810, 1300, "YOURS", "lab-fg mid sm"), C.commit);
          K.reveal(tl, K.txt(svg, 360, 1300, "ALREADY THERE", "lab mid sm"), C.commit);
          var ok = el("g", {}, svg);
          K.check(ok, 230, 1420, 22);
          K.txt(ok, 275, 1430, "BUILDS ON ITS LATEST", "lab-fg");
          K.txt(ok, 275, 1480, "IF NOT: REJECTED", "lab sm");
          K.pop(tl, ok, C.builds - 0.15);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"type": "type", "push": "push", "github": "github", "five": "five",
                                  "happened": "happened"}, {}),
    ("f02-objects", "02-objects.html", {"commits": "commits", "folders": "folders", "files": "files",
                                        "objects": "objects", "hash": "hash", "content": "content"}, {}),
    ("f03-ask", "03-ask.html", {"asks": "asks", "server": "server", "commit": "commit", "branch": "branch",
                                "points": "points"}, {}),
    ("f04-missing", "04-missing.html", {"works": "works", "objects": "objects", "server": "server",
                                        "missing": "missing"}, {}),
    ("f05-pack", "05-pack.html", {"compresses": "compresses", "packfile": "packfile", "sends": "sends"}, {}),
    ("f06-update", "06-update.html", {"server": "server", "branch": "branch", "commit": "commit",
                                      "builds": "builds", "latest": "latest"}, {}),
    ("f07-recap", "07-recap.html", {"missing": "missing", "travel": "travel", "fast": "fast"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "this", "follow": "follow",
                                    "n82": "eighty-two"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"git", "push", "github", "five"},
    {"commits", "folders", "files", "objects", "hash", "content"},
    {"asks", "server", "commit", "branch"},
    {"objects", "server", "missing"},
    {"compresses", "packfile", "sends"},
    {"server", "branch", "commit", "builds", "latest"},
    {"only", "missing", "objects", "travel", "fast"},
    {"save", "follow", "part", "eighty-two"},
]

EPISODE = "81"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["OBJS", "ASK", "DIFF", "PACK", "UPDATE"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["EVERYTHING IS AN OBJECT", "ASK FOR THE BRANCHES", "FIND WHAT IS MISSING", "ONE PACKFILE", "MOVE THE BRANCH"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("missing", 2), ("travel", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["ONLY THE MISSING OBJECTS", "TRAVEL IN ONE PACKFILE"], ["missing", "travel"],
            "THAT IS WHY PUSHES ARE FAST", "fast")
write_close(EP, 82, "eighty-two")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep81 templates written")
