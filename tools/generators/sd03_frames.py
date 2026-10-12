"""Write Episode 03's panel templates (one-off generator; the .tpl files are the source afterwards)."""
from pathlib import Path

EPISODES = Path(__file__).resolve().parents[2] / "episodes"
FR = EPISODES / "sd03-caching/src/frames"
SD02 = EPISODES / "sd02-load-balancer/src/frames"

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

frames = {}

frames["01-hook"] = dict(note="Hook (and the cover): the same request twice, a long bar and a short one. Why?", css='''        .rowl { font: 500 30px "Geist Mono", monospace; letter-spacing: 0.08em; fill: #8c8c8a; }
        .rowv { font: 600 30px "Geist Mono", monospace; letter-spacing: 0.04em; fill: #f2f2f0; text-anchor: end; }
''', body='''
          // everything here is on screen at frame 1, because frame 1 is the cover
          function row(y, label, value, len) {
            var g = el("g", {}, svg);
            el("text", { x: 140, y: y, class: "rowl" }, g).textContent = label;
            el("text", { x: 940, y: y, class: "rowv" }, g).textContent = value;
            el("path", { d: "M150 " + (y + 52) + "H930", class: "bar-t" }, g);
            el("path", { d: "M150 " + (y + 52) + "H" + (150 + len), class: "bar-f" }, g);
            return g;
          }
          var r1 = row(1080, "1ST REQUEST", "2 SECONDS", 780);
          var r2 = row(1240, "2ND REQUEST", "ALMOST INSTANT", 28);
          var why = G.pill(svg, 540, 1420, "WHY?", { align: "mid", size: 40, h: 64 });

          // focus follows the voice: first row, then second, then the question
          tl.fromTo(r2, { opacity: 1 }, { opacity: 0.35, duration: 0.3, immediateRender: false }, C.first - 0.1);
          tl.fromTo(r2, { opacity: 0.35 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.second - 0.1);
          tl.fromTo(r1, { opacity: 1 }, { opacity: 0.35, duration: 0.3, immediateRender: false }, C.second - 0.1);
          tl.fromTo(r1, { opacity: 0.35 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.why - 0.1);
          tl.fromTo(why, { scale: 1, transformOrigin: "50% 50%" }, { scale: 1.12, duration: 0.15, ease: "power2.out", immediateRender: false }, C.why);
          tl.fromTo(why, { scale: 1.12, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, C.why + 0.15);
''')

frames["02-slow"] = dict(note="The slow trip: no cache yet, the request goes all the way to the database and back.", css="", body='''
          var r = CS.scene(svg, { cache: false });
          var slow = G.pill(svg, 640, 1255, "SLOW", { align: "mid", size: 28 });
          tl.fromTo(slow, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, C.slow - 0.05);
          var t0 = C.goes - 0.1, down = Math.max(0.6, C.database - t0 - 0.3);
          CS.travel(tl, r, CS.B, [[CS.SV, 0.3], [CS.DB, down]], t0);
          CS.lit(tl, r.dbLit, t0 + 0.3, down + 1.2);
          CS.travel(tl, r, CS.DB, [[CS.SV, 0.9], [CS.B, 0.3]], C.trip - 0.2);
''')

frames["03-cache"] = dict(note="The cache appears next to the server, and a copy goes into it.", css="", body='''
          var r = CS.scene(svg);
          tl.fromTo(r.cache.g, { opacity: 0, y: -24 }, { opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }, C.memory - 0.3);
          tl.fromTo(r.caLine, { opacity: 0 }, { opacity: 1, duration: 0.35 }, C.memory);
          var it = CS.item(svg);
          var t = CS.travel(tl, r, CS.SV, [[CS.CA, 0.45]], C.copy - 0.05);
          tl.fromTo(it, { opacity: 0, y: -10 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, t - 0.1);
          var redis = G.pill(svg, 790, 1250, "e.g. REDIS", { align: "mid", size: 26, outline: true });
          tl.fromTo(redis, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, C.redis - 0.1);
''')

frames["04-hit"] = dict(note="Cache hit: the copy is there, so the answer comes straight back. The database isn't touched.", css="", body='''
          var r = CS.scene(svg);
          var it = CS.item(svg);
          it.setAttribute("opacity", 1);
          var ok = CS.check(svg, 880, 1032);
          CS.travel(tl, r, CS.B, [[CS.SV, 0.28], [CS.CA, 0.32]], C.checks - 0.15);
          CS.lit(tl, r.caLit, C.checks + 0.13, 0.5);
          tl.fromTo(ok, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }, C.found);
          var hit = G.pill(svg, 790, 1250, "CACHE HIT", { align: "mid", size: 28 });
          tl.fromTo(hit, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, C.hit - 0.05);
          CS.travel(tl, r, CS.CA, [[CS.SV, 0.22], [CS.B, 0.22]], C.fast - 0.25);
          tl.fromTo(r.db, { opacity: 1 }, { opacity: 0.35, duration: 0.3, immediateRender: false }, C.checks);
''')

frames["05-miss"] = dict(note="Cache miss: not there, so the server asks the database, then saves a copy for next time.", css="", body='''
          var r = CS.scene(svg);
          var no = CS.cross(svg, 880, 1032);
          var it = CS.item(svg);
          CS.travel(tl, r, CS.B, [[CS.SV, 0.25], [CS.CA, 0.3]], C.not - 0.35);
          tl.fromTo(no, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.there - 0.05);
          var miss = G.pill(svg, 790, 1250, "CACHE MISS", { align: "mid", size: 28, outline: true });
          tl.fromTo(miss, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, C.miss - 0.05);
          // to the database and back
          CS.travel(tl, r, CS.SV, [[CS.DB, 0.55], [CS.SV, 0.45]], C.asks - 0.15);
          CS.lit(tl, r.dbLit, C.asks - 0.15, 1.0);
          // save a copy, then answer
          tl.fromTo([no, miss], { opacity: 1 }, { opacity: 0, duration: 0.25, immediateRender: false }, C.saves - 0.1);
          var s = CS.travel(tl, r, CS.SV, [[CS.CA, 0.4]], C.saves - 0.05);
          tl.fromTo(it, { opacity: 0, y: -10 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, s - 0.1);
          CS.travel(tl, r, CS.SV, [[CS.B, 0.3]], C.next);
''')

frames["06-ttl"] = dict(note="TTL: every copy gets a timer, and it expires when the timer runs out.", css="", body='''
          var r = CS.scene(svg);
          var it = CS.item(svg);
          it.setAttribute("opacity", 1);
          var cx = 870, cy = 1032, R = 24, len = 2 * Math.PI * R;
          var track = el("circle", { cx: cx, cy: cy, r: R, class: "ring-t", opacity: 0 }, svg);
          var ring = el("circle", { cx: cx, cy: cy, r: R, class: "ring", opacity: 0, transform: "rotate(-90 " + cx + " " + cy + ")",
            "stroke-dasharray": len.toFixed(1) + " " + len.toFixed(1), "stroke-dashoffset": 0 }, svg);
          tl.fromTo(it, { opacity: 1 }, { opacity: 0.55, duration: 0.4, immediateRender: false }, C.old - 0.1);
          tl.fromTo([track, ring], { opacity: 0 }, { opacity: 1, duration: 0.3 }, C.timer - 0.1);
          tl.fromTo(ring, { attr: { "stroke-dashoffset": 0 } }, { attr: { "stroke-dashoffset": len }, duration: Math.max(0.8, C.expires - C.timer), ease: "none", immediateRender: false }, C.timer);
          var ttl = G.pill(svg, 790, 1250, "TTL · TIME TO LIVE", { align: "mid", size: 28 });
          tl.fromTo(ttl, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, C.ttl - 0.05);
          tl.fromTo([it, track, ring], { opacity: 1 }, { opacity: 0, duration: 0.35, immediateRender: false }, C.expires + 0.05);
''')

for name, f in frames.items():
    (FR / (name + ".tpl")).write_text(HEAD % f, encoding="utf-8")

recap = (SD02 / "07-recap.tpl").read_text(encoding="utf-8")
for a, b in [
    ('var ITEMS = ["LOAD BALANCER", "ROUND ROBIN", "HEALTH CHECKS", "HORIZONTAL SCALING"];', 'var ITEMS = ["CACHE HIT", "CACHE MISS", "TTL"];'),
    ('var CUE = [C.balancer, C.robin, C.health, C.horizontal];', 'var CUE = [C.hit, C.miss, C.ttl];'),
    ('M" + X + " 1010V1330', 'M" + X + " 1040V1290'),
    ('var y = 1060 + i * 90', 'var y = 1100 + i * 90'),
    ('var nt = i < rows.length - 1 ? CUE[i + 1] - 0.12 : C.address - 0.1;', 'var nt = i < rows.length - 1 ? CUE[i + 1] - 0.12 : C.why - 0.1;'),
    ('"ONE ADDRESS · A MILLION USERS"', '"THE SECOND REQUEST IS FASTER"'),
    ('ease: "back.out(2)" }, C.address - 0.1);', 'ease: "back.out(2)" }, C.why - 0.1);'),
    ('// "One address, a million users."', "// \"That's why the second request is faster.\""),
    ('// Recap: the four names, one lit at a time as each is said.', '// Recap: the three names, one lit at a time as each is said.'),
]:
    assert a in recap, a[:60]
    recap = recap.replace(a, b)
(FR / "07-recap.tpl").write_text(recap, encoding="utf-8")

close = (SD02 / "08-close.tpl").read_text(encoding="utf-8")
close = close.replace("FOLLOW FOR PART 3 →", "FOLLOW FOR PART 4 →").replace("follow for part three", "follow for part four")
(FR / "08-close.tpl").write_text(close, encoding="utf-8")
print("wrote", sorted(p.name for p in FR.glob("*.tpl")))
