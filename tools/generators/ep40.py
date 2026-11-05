import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd40-s3-outage"

# Facts follow AWS's "Summary of the Amazon S3 Service Disruption in the Northern Virginia (US-EAST-1) Region"
# (aws.amazon.com/message/41926/). The command's text and the wrong input were never published, so nothing on screen
# quotes them; the index rows are labelled SIMPLIFIED.
SCENE = KIT + r'''// Episode 40's picture (AWS's S3 summary, 28 Feb 2017, simplified): S3 as a bucket, its servers as a row of small
// racks, the index as a card of object -> location rows, and the tool's new floor: a MINIMUM line it won't cross.
var S3 = (function () {
  var el = G.el;
  // a bucket: open top ellipse, sides narrowing to a rounded base
  function bucket(parent, cx, cy, s) {
    s = s || 1;
    var g = el("g", {}, parent), w = 90 * s, b = 64 * s, h = 120 * s, top = cy - h / 2;
    el("path", { d: "M" + (cx - w) + " " + top + "L" + (cx - b) + " " + (top + h) + "A" + b + " " + 20 * s + " 0 0 0 " + (cx + b) + " " + (top + h) + "L" + (cx + w) + " " + top + "Z", class: "cyl" }, g);
    el("ellipse", { cx: cx, cy: top, rx: w, ry: 24 * s, class: "cyl-top" }, g);
    return g;
  }
  // a row of n small servers from x0, spaced by step; returns their groups
  function rack(parent, x0, y, n, step) {
    var out = [];
    for (var i = 0; i < n; i++) {
      var g = el("g", {}, parent), x = x0 + i * step;
      el("rect", { x: x - 26, y: y - 36, width: 52, height: 72, rx: 6, class: "card-fg" }, g);
      el("path", { d: "M" + (x - 14) + " " + (y - 14) + "H" + (x + 14) + "M" + (x - 14) + " " + (y + 2) + "H" + (x + 14), class: "ln" }, g);
      el("circle", { cx: x, cy: y + 20, r: 4, class: "fg" }, g);
      out.push(g);
    }
    return out;
  }
  return { bucket: bucket, rack: rack };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): one wrong input took Amazon S3 down for hours.", body='''
          var wrong = G.pill(svg, 540, 1050, "ONE WRONG INPUT", { align: "mid", size: 30, h: 54 });
          var b = S3.bucket(svg, 540, 1210, 1);
          K.cross(svg, 650, 1150, 24);
          K.txt(svg, 540, 1330, "AMAZON S3 · N. VIRGINIA", "lab-fg mid");
          K.txt(svg, 540, 1380, "DOWN FOR HOURS", "lab mid");
          K.txt(svg, 150, 1462, "FEB 28, 2017", "lab-fg");
          G.pill(svg, 930, 1453, "SOURCE: AWS SUMMARY", { align: "end", size: 22, h: 38, outline: true });
          K.punch(tl, wrong, C.wrong - 0.05, 1.06);
          K.punch(tl, b, C.s3 - 0.05, 1.06);
''')
FR["02-playbook"] = dict(note="February 28th, 2017. An engineer followed a playbook to remove a few servers used for S3 billing.", body='''
          K.person(svg, 190, 1110, 0.9);
          var pb = el("g", {}, svg);
          K.card(pb, 590, 1110, 560, 130, null, { lit: true });
          K.txt(pb, 590, 1095, "PLAYBOOK", "lab-fg mid");
          K.txt(pb, 590, 1140, "REMOVE A FEW BILLING SERVERS", "lab mid sm");
          K.pop(tl, pb, C.playbook - 0.15);
          var row = S3.rack(svg, 165, 1340, 12, 68);
          var bill = el("g", {}, svg);
          [0, 1].forEach(function (k) { el("rect", { x: 165 + k * 68 - 32, y: 1298, width: 64, height: 84, rx: 9, class: "s3-ring" }, bill); });
          K.txt(bill, 199, 1440, "BILLING", "lab-fg mid sm");
          K.pop(tl, bill, C.billing - 0.2);
''')
FR["03-typo"] = dict(note="One input was typed wrong, and far more servers were removed than intended.", body='''
          var inp = el("g", {}, svg);
          K.card(inp, 540, 1080, 380, 80, null, { lit: true });
          K.txt(inp, 540, 1091, "INPUT", "lab-fg mid");
          var x = K.cross(svg, 760, 1080, 22);
          K.popIn(tl, x, C.wrong - 0.12);
          var row = S3.rack(svg, 165, 1270, 12, 68);
          var gone = el("g", {}, svg);
          row.slice(0, 9).forEach(function (r) { gone.appendChild(r); });
          K.fade(tl, gone, C.far - 0.1, 1, 0.18, 0.5);
          var brk = el("g", {}, svg);
          el("path", { d: "M133 1330V1346H743V1330", class: "ln-fg" }, brk);
          K.txt(brk, 438, 1392, "FAR MORE THAN INTENDED", "lab-fg mid");
          K.pop(tl, brk, C.removed - 0.15);
''')
FR["04-index"] = dict(note="Those servers also ran S3's index, which tracks where every object lives. No index, no reads or writes.", body='''
          var idx = K.sheet(svg, 190, 1030, 700, [{ t: "S3 INDEX (SIMPLIFIED)", c: "lab-fg" }, { t: "photo.jpg   → rack 12", c: "k-code-d" },
            { t: "report.pdf  → rack 3", c: "k-code-d" }, { t: "backup.zip  → rack 7", c: "k-code-d" }], { lh: 50 });
          K.pop(tl, idx, C.index - 0.15);
          var no = el("g", {}, svg);
          [[380, "NO READS"], [700, "NO WRITES"]].forEach(function (r) {
            G.pill(no, r[0], 1360, r[1], { align: "mid", size: 28, h: 50 });
          });
          K.fade(tl, idx, C.reads - 0.3, 1, 0.3, 0.4);
          K.pop(tl, no, C.reads - 0.15);
''')
FR["05-restart"] = dict(note="The index needed a full restart, not done at that size in years. It took hours.", body='''
          K.txt(svg, 540, 1070, "FULL RESTART", "lab-fg mid");
          var m = K.meter(svg, 200, 1150, 680, 0.02);
          tl.fromTo(m.fill, { attr: { d: "M200 1150H214" } }, { attr: { d: "M200 1150H880" }, duration: 3.2, ease: "none", immediateRender: false }, K.at(C.restart));
          K.pop(tl, G.pill(svg, 540, 1270, "NOT DONE AT THIS SIZE IN YEARS", { align: "mid", size: 26, h: 46, outline: true }), C.years - 0.2);
          K.popIn(tl, G.pill(svg, 540, 1400, "IT TOOK HOURS", { align: "mid", size: 32, h: 58 }), C.hours - 0.15);
''')
FR["06-fix"] = dict(note="The fix: the tool now removes servers slowly, and never below a system's minimum.", body='''
          var row = S3.rack(svg, 200, 1200, 10, 76);
          var floor = el("g", {}, svg);
          el("path", { d: "M618 1130V1290", class: "s3-floor" }, floor);
          K.txt(floor, 618, 1110, "MINIMUM", "lab-fg mid");
          [9, 8, 7, 6].forEach(function (k, i) { K.fade(tl, row[k], C.slowly - 0.2 + i * 0.45, 1, 0.15, 0.4); });
          var no = el("g", {}, svg);
          K.cross(no, 300, 1330, 22);
          K.txt(no, 340, 1340, "REFUSED BELOW MINIMUM", "lab-fg");
          K.pop(tl, no, C.minimum - 0.2);
          K.pop(tl, G.pill(svg, 540, 1450, "SLOWLY, AND NEVER TOO FAR", { align: "mid", size: 26, h: 46, outline: true }), C.never - 0.15);
''')

CSS = '''
.s3-ring { fill: none; stroke: #f2f2f0; stroke-width: 3; stroke-dasharray: 8 7; }
.s3-floor { stroke: #f2f2f0; stroke-width: 4; stroke-dasharray: 10 8; fill: none; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"one": "one", "wrong": "wrong", "input": "input", "amazon": "amazon", "s3": "s3",
                                  "hours": "hours", "tools": "tools", "guardrail": "guardrail"}, {}),
    ("f02-playbook", "02-playbook.html", {"february": "february", "engineer": "engineer", "followed": "followed",
                                          "playbook": "playbook", "remove": "remove", "few": "few",
                                          "servers": "servers", "billing": "billing"}, {}),
    ("f03-typo", "03-typo.html", {"one": "one", "input": "input", "typed": "typed", "wrong": "wrong", "far": "far",
                                  "more": "more", "servers": "servers", "removed": "removed",
                                  "intended": "intended"}, {}),
    ("f04-index", "04-index.html", {"servers": "servers", "index": "index", "tracks": "tracks", "every": "every",
                                    "object": "object", "lives": "lives", "reads": "reads", "writes": "writes"}, {}),
    ("f05-restart", "05-restart.html", {"index": "index", "needed": "needed", "full": "full", "restart": "restart",
                                        "size": "size", "years": "years", "hours": "hours"}, {}),
    ("f06-fix", "06-fix.html", {"fix": "fix", "tool": "tool", "removes": "removes", "servers": "servers",
                                "slowly": "slowly", "never": "never", "below": "below", "minimum": "minimum"}, {}),
    ("f07-recap", "07-recap.html", {"wrong": "wrong", "guardrail": "guardrail", "hours": "hours",
                                    "refuse": "refuse"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n41": "forty-one"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"wrong", "input", "amazon", "s3", "hours", "guardrail"},
    {"2017", "playbook", "remove", "few", "servers", "billing"},
    {"input", "wrong", "far", "more", "removed"},
    {"index", "every", "object", "reads", "writes"},
    {"full", "restart", "years", "hours"},
    {"fix", "slowly", "never", "minimum"},
    {"wrong", "input", "guardrail", "hours", "refuse"},
    {"save", "follow", "part", "forty-one"},
]

EPISODE = "40"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["CMD", "TYPO", "INDEX", "HOURS", "FIX"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["THE PLAYBOOK", "ONE WRONG INPUT", "THE INDEX GOES", "FULL RESTART", "THE GUARDRAIL"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("wrong", 1), ("guardrail", 4), ("hours", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["ONE WRONG INPUT", "NO GUARDRAIL", "HOURS DOWN"], ["wrong", "guardrail", "hours"],
            "MAKE TOOLS REFUSE BIG MISTAKES", "refuse")
write_close(EP, 41, "forty-one")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS + CSS)
print("ep40 templates written")
