<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .rowl { font: 500 30px "Geist Mono", monospace; letter-spacing: 0.08em; fill: #8c8c8a; }
        .rowv { font: 600 30px "Geist Mono", monospace; letter-spacing: 0.04em; fill: #f2f2f0; text-anchor: end; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg></div>
      </div>
      <script>
        /*__LIB__*/
        /*__SCENE__*/
        /*__CUES__*/
        (function () {
          // Hook (and the cover): the same request twice, a long bar and a short one. Why?
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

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

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
