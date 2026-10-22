<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .who { font: 500 24px "Geist Mono", monospace; fill: #8c8c8a; letter-spacing: 0.1em; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg></div>
      </div>
      <script>
        /*__LIB__*/
        /*__SCENE__*/
        /*__CUES__*/
        (function () {
          // Logged-in users by ID, anonymous ones by IP; each gets its own token bucket (part 6).
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          function row(y, label, key, dashed) {
            var g = el("g", {}, svg);
            el("circle", { cx: 170, cy: y - 16, r: 16, class: dashed ? "usr-d" : "usr-h" }, g);
            el("path", { d: "M138 " + (y + 30) + "Q170 " + (y - 2) + " 202 " + (y + 30), class: dashed ? "usr-d" : "usr-b" }, g);
            el("text", { x: 240, y: y - 22, class: "who" }, g).textContent = label;
            var c = RL.chip(g, 240 + (key.length * 26 * 0.64 + 32) / 2, y + 22, key, { size: 26, h: 44 });
            var a = el("g", {}, g);
            el("path", { d: "M620 " + y + "H700", class: "ln-fg" }, a);
            G.arrowHead(a, 702, y, 0);
            return { g: g, c: c, a: a };
          }
          var r1 = row(1150, "LOGGED IN", "ID 42");
          var r2 = row(1350, "ANONYMOUS", "IP 203.0.113.7", true);
          var b1 = RL.bucket(svg, 800, 1150, 4), b2 = RL.bucket(svg, 800, 1350, 4);
          RL.pop(tl, r1.g, C.loggedin - 0.1);
          tl.fromTo(r1.c, { opacity: 0.25 }, { opacity: 1, duration: 0.25, immediateRender: false }, C.id - 0.1);
          RL.pop(tl, r2.g, C.anonymous - 0.1);
          tl.fromTo(r2.c, { opacity: 0.25 }, { opacity: 1, duration: 0.25, immediateRender: false }, C.ip - 0.1);
          [r1.c, r2.c].forEach(function (c) { c.setAttribute("opacity", 0.25); });
          [r1.a, r2.a, b1, b2].forEach(function (n) { n.setAttribute("opacity", 0); });
          [[r1.a, b1], [r2.a, b2]].forEach(function (p, i) {
            tl.fromTo(p, { opacity: 0 }, { opacity: 1, duration: 0.35, ease: "power2.out", immediateRender: false }, C.counting - 0.1 + i * 0.2);
          });
          var tb = G.pill(svg, 540, 1470, "TOKEN BUCKET · PART 6", { align: "mid", size: 28 });
          RL.pop(tl, tb, C.bucket - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
