import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd68-gitlab-outage"

# Facts follow GitLab's "Postmortem of database outage of January 31" (2017). Nothing on screen quotes the exact
# command; host names are shown only as PRIMARY and REPLICA.
SCENE = KIT + r'''// Episode 68's picture (GitLab's postmortem, simplified): the primary and replica as two database cylinders,
// the backups as a short checklist, and a timeline with the one snapshot that existed.
var GL = (function () {
  var el = G.el;
  // the two databases side by side; returns {p, r}
  function pair(parent, y) {
    return { p: K.db(parent, 300, y, 110, 120, "PRIMARY", true), r: K.db(parent, 780, y, 110, 120, "REPLICA") };
  }
  return { pair: pair };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): one wrong command deleted GitLab's database; your backups might not work either.", body='''
          var d = el("g", {}, svg);
          K.db(d, 540, 1040, 130, 140, "PRODUCTION DATABASE", true);
          var x = K.cross(svg, 650, 1030, 26);
          var p = G.pill(svg, 540, 1360, "ONE WRONG COMMAND", { align: "mid", size: 30, h: 54 });
          K.txt(svg, 150, 1462, "JAN 31, 2017", "lab-fg");
          G.pill(svg, 930, 1453, "SOURCE: GITLAB POSTMORTEM", { align: "end", size: 22, h: 38, outline: true });
          K.punch(tl, p, C.wrong - 0.05, 1.06);
          K.punch(tl, x, C.deleted - 0.05, 1.2);
''')
FR["02-lag"] = dict(note="January 31st, 2017. Heavy spam load made GitLab's replica database fall behind the primary.", body='''
          var g = GL.pair(svg, 1030);
          var ar = K.arrow(svg, [430, 1090], [650, 1090]);
          K.reveal(tl, K.txt(svg, 540, 1070, "COPY", "lab mid sm"), C.replica - 0.2);
          K.pop(tl, G.pill(svg, 300, 1330, "SPAM LOAD", { align: "mid", size: 26, h: 46, outline: true }), C.spam - 0.12);
          var m = K.meter(svg, 600, 1330, 360, 0.15);
          K.reveal(tl, K.txt(svg, 780, 1300, "LAG", "lab mid sm"), C.behind - 0.4);
          tl.fromTo(m.fill, { attr: { d: "M600 1330H654" } }, { attr: { d: "M600 1330H960" }, duration: 1.6, ease: "power1.in", immediateRender: false }, K.at(C.behind - 0.3));
          K.reveal(tl, K.txt(svg, 780, 1400, "FALLING BEHIND", "lab-fg mid"), C.behind);
''')
FR["03-wipe"] = dict(note="To reset the replica, an engineer wiped its data folder, but on the primary. About 300 gigabytes, gone.", body='''
          var g = GL.pair(svg, 1030);
          var meant = K.arrow(svg, [780, 1305], [780, 1248], "ln");
          K.reveal(tl, meant, C.reset - 0.1);
          K.reveal(tl, K.txt(svg, 780, 1340, "MEANT: WIPE THIS ONE", "lab mid sm"), C.reset);
          var hit = K.arrow(svg, [300, 1305], [300, 1248]);
          K.drawArrow(tl, hit, C.primary - 0.2, 0.3);
          K.reveal(tl, K.txt(svg, 300, 1340, "RAN HERE", "lab-fg mid sm"), C.primary);
          K.fade(tl, g.p, C.primary + 0.2, 1, 0.25, 0.5);
          K.popIn(tl, G.pill(svg, 540, 1440, "ABOUT 300 GB, GONE", { align: "mid", size: 32, h: 58 }), C.gigabytes - 0.12);
''')
FR["04-backups"] = dict(note="The regular database dumps had been failing quietly: wrong tool version, and the alert emails were rejected.", body='''
          K.txt(svg, 540, 1050, "THE BACKUPS", "lab-fg mid");
          [[C.dumps, "DATABASE DUMPS", "WRONG VERSION"], [C.alert, "FAILURE EMAILS", "REJECTED"]].forEach(function (r, k) {
            var g = el("g", {}, svg), y = 1160 + k * 130;
            el("rect", { x: 160, y: y - 48, width: 760, height: 96, rx: 14, class: "card-fg" }, g);
            K.txt(g, 200, y - 6, r[1], "lab-fg");
            K.txt(g, 200, y + 30, r[2], "lab sm");
            K.cross(g, 860, y, 22);
            K.pop(tl, g, r[0] - 0.15);
          });
          K.pop(tl, G.pill(svg, 540, 1440, "FAILING QUIETLY", { align: "mid", size: 28, h: 50, outline: true }), C.quietly - 0.12);
''')
FR["05-snapshot"] = dict(note="What saved them: a disk snapshot made six hours earlier, for a staging copy.", body='''
          var ax = el("g", {}, svg);
          K.seg(ax, [160, 1200], [920, 1200], "ln-dim");
          K.pop(tl, ax, C.saved - 0.2);
          var out = el("g", {}, svg);
          K.cross(out, 840, 1200, 22);
          K.txt(out, 840, 1270, "OUTAGE", "lab-fg mid sm");
          K.pop(tl, out, C.saved - 0.1);
          var snap = el("g", {}, svg);
          el("rect", { x: 236, y: 1166, width: 68, height: 68, rx: 10, class: "card-fg" }, snap);
          el("circle", { cx: 270, cy: 1200, r: 16, class: "ln-fg" }, snap);
          K.txt(snap, 270, 1270, "DISK SNAPSHOT", "lab-fg mid sm");
          K.pop(tl, snap, C.snapshot - 0.15);
          var br = el("g", {}, svg);
          el("path", { d: "M270 1110V1095H840V1110", class: "ln-fg" }, br);
          K.txt(br, 555, 1075, "6 HOURS EARLIER", "lab-fg mid");
          K.pop(tl, br, C.six - 0.12);
          K.pop(tl, G.pill(svg, 540, 1400, "TAKEN FOR A STAGING COPY", { align: "mid", size: 26, h: 48, outline: true }), C.staging - 0.12);
''')
FR["06-cost"] = dict(note="GitLab was down about 18 hours, and lost those six hours of data, at least five thousand projects.", body='''
          var a = el("g", {}, svg);
          K.txt(a, 540, 1100, "~18 HOURS", "k-big");
          K.txt(a, 540, 1160, "DOWN", "lab mid");
          K.pop(tl, a, C.down - 0.15);
          var b = el("g", {}, svg);
          K.txt(b, 540, 1290, "6 HOURS OF DATA LOST", "lab-fg mid");
          K.pop(tl, b, C.lost - 0.12);
          K.popIn(tl, G.pill(svg, 540, 1400, "5,000+ PROJECTS", { align: "mid", size: 32, h: 58 }), C.thousand - 0.12);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"wrong": "wrong", "command": "command", "deleted": "deleted",
                                  "gitlab": "gitlab's", "database": "database", "backups": "backups"}, {}),
    ("f02-lag", "02-lag.html", {"january": "january", "spam": "spam", "load": "load", "replica": "replica",
                                "behind": "behind", "primary": "primary"}, {}),
    ("f03-wipe", "03-wipe.html", {"reset": "reset", "replica": "replica", "engineer": "engineer", "wiped": "wiped",
                                  "primary": "primary", "gigabytes": "gigabytes", "gone": "gone"}, {}),
    ("f04-backups", "04-backups.html", {"regular": "regular", "dumps": "dumps", "quietly": "quietly",
                                        "version": "version", "alert": "alert", "rejected": "rejected"}, {}),
    ("f05-snapshot", "05-snapshot.html", {"saved": "saved", "disk": "disk", "snapshot": "snapshot", "six": "six",
                                          "earlier": "earlier", "staging": "staging"}, {}),
    ("f06-cost", "06-cost.html", {"down": "down", "hours": "hours", "lost": "lost", "data": "data",
                                  "thousand": "thousand", "projects": "projects"}, {}),
    ("f07-recap", "07-recap.html", {"backup": "backup", "never": "never", "restore": "restore", "hope": "hope",
                                    "test": "test", "restore2": "restore"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n69": "sixty-nine"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"wrong", "command", "deleted", "gitlab's", "database", "backups"},
    {"2017", "spam", "replica", "behind", "primary"},
    {"replica", "wiped", "primary", "300", "gigabytes", "gone"},
    {"dumps", "failing", "quietly", "version", "rejected"},
    {"saved", "snapshot", "six", "staging"},
    {"down", "18", "hours", "lost", "thousand", "projects"},
    {"backup", "never", "restore", "hope", "test"},
    {"save", "follow", "part", "sixty-nine"},
]

EPISODE = "68"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["LAG", "WIPE", "DUMPS", "SNAP", "COST"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["THE REPLICA FALLS BEHIND", "THE WRONG HOST", "BACKUPS THAT FAILED", "ONE SNAPSHOT LEFT", "THE COST"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("backup", 2), ("restore", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["UNTESTED BACKUP = HOPE", "TEST THE RESTORE"], ["hope", "test"],
            "RESTORE IT BEFORE YOU NEED IT", "restore2")
write_close(EP, 69, "sixty-nine")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep68 templates written")
