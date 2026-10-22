<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg></div>
      </div>
      <script>
        /*__LIB__*/
        /*__SCENE__*/
        /*__CUES__*/
        (function () {
          // Hook (and the cover): the laptop asks for google.com; four servers, still dim, will find it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          DN.lapLine(lines, "ln-dim");
          [0, 1, 2].forEach(function (k) { DN.fan(lines, k, "ln-dim"); });
          var ghosts = [DN.resolver(top), DN.ns(top, 0, false), DN.ns(top, 1, false), DN.ns(top, 2, false)];
          ghosts.forEach(function (g) { g.setAttribute("opacity", 0.3); });
          DN.laptop(top);
          var ask = DN.bubble(svg, 120, 1110, "google.com → ?", { size: 32 });
          var four = G.pill(svg, 120, 1468, "4 SERVERS FIND IT", { size: 30, h: 54 });
          DN.pulse(tl, ask, C.googlecom - 0.05, 1.06);
          DN.pulse(tl, four, C.four - 0.05);
          ghosts.forEach(function (g, i) {
            tl.fromTo(g, { opacity: 0.3 }, { opacity: 0.85, duration: 0.3, immediateRender: false }, C.four + 0.1 + i * 0.12);
          });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
