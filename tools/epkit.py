"""Helpers for writing a new Packet Path episode's panel templates and build config.

A new episode's generator (its scene.js, step panels and build CONFIG) imports these; see
tools/generators/ep04.py for a complete example:

    import sys; sys.path.insert(0, r"<packetpath>/tools")
    from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

The recap and close panels come from tools/templates/ (recap.tpl, close.tpl).
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EPS = ROOT / "episodes"
TPL = ROOT / "tools" / "templates"

HEAD = '''<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
%(css)s      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg></div>
      </div>
      <script>
        /*__LIB__*/
        /*__SCENE__*/
        /*__CUES__*/
        (function () {
          // %(note)s
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });
%(body)s
          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
'''


def write_frames(ep, frames):
    """frames: {"01-hook": {"note": ..., "body": js, "css": optional}, ...} -> src/frames/*.tpl"""
    fr = EPS / ep / "src" / "frames"
    fr.mkdir(parents=True, exist_ok=True)
    for name, f in frames.items():
        f.setdefault("css", "")
        (fr / (name + ".tpl")).write_text(HEAD % f, encoding="utf-8")


def write_recap(ep, items, cues, pill, pill_cue):
    """Recap panel: names lit one at a time as each is said, then a summary pill on pill_cue."""
    s = (TPL / "recap.tpl").read_text(encoding="utf-8")
    n = len(items)
    top = 1100 if n <= 3 else 1060
    reps = [
        ('var ITEMS = ["CACHE HIT", "CACHE MISS", "TTL"];', "var ITEMS = %s;" % repr(items).replace("'", '"')),
        ('var CUE = [C.hit, C.miss, C.ttl];', "var CUE = [%s];" % ", ".join("C." + c for c in cues)),
        ('M" + X + " 1040V1290', 'M" + X + " %dV%d' % (top - 60, top + (n - 1) * 90 + 10)),
        ('var y = 1100 + i * 90', 'var y = %d + i * 90' % top),
        ('C.why - 0.1;', 'C.%s - 0.1;' % pill_cue),
        ('"THE SECOND REQUEST IS FASTER"', '"%s"' % pill),
        ('ease: "back.out(2)" }, C.why - 0.1);', 'ease: "back.out(2)" }, C.%s - 0.1);' % pill_cue),
        ("// \"That's why the second request is faster.\"", "// the summary line"),
        ('// Recap: the three names, one lit at a time as each is said.', '// Recap: the names, one lit at a time as each is said.'),
    ]
    for a, b in reps:
        assert a in s, a[:60]
        s = s.replace(a, b)
    (EPS / ep / "src" / "frames" / "07-recap.tpl").write_text(s, encoding="utf-8")


def write_close(ep, part_num, part_word):
    """Close panel: bookmark + "Save this." + FOLLOW FOR PART N."""
    s = (TPL / "close.tpl").read_text(encoding="utf-8")
    s = s.replace("FOLLOW FOR PART 4 →", "FOLLOW FOR PART %d →" % part_num).replace("follow for part four", "follow for part " + part_word)
    (EPS / ep / "src" / "frames" / "08-close.tpl").write_text(s, encoding="utf-8")


def configure_build(ep, config_text):
    """Replace the FRAMES/KEYWORDS/STAGES/TAGS/RECAP_WORDS block in the episode's tools/build.py."""
    p = EPS / ep / "tools" / "build.py"
    s = p.read_text(encoding="utf-8")
    a = s.index("FRAMES = [")
    b = s.index("def load_beats")
    p.write_text(s[:a] + config_text.strip() + "\n\n\n" + s[b:], encoding="utf-8")


def add_css(ep, css):
    p = EPS / ep / "src" / "panel.css"
    s = p.read_text(encoding="utf-8")
    if css.strip() not in s:
        p.write_text(s.rstrip() + "\n" + css.strip() + "\n", encoding="utf-8")
