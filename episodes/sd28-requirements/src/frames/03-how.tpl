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
          // Non-functional ones say how well it does it: how fast, how available, how big it can grow.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          RQ.list(svg, 540, 1215, 640, 380, "NON-FUNCTIONAL · HOW WELL");
          [[C.fast, "FAST", 0.8], [C.available, "AVAILABLE", 0.95], [C.grow, "GROWS", 0.6]].forEach(function (r, k) {
            var g = el("g", {}, svg), y = 1180 + k * 78;
            K.txt(g, 280, y, r[1], "mono-fg");
            K.meter(g, 560, y - 10, 240, r[2]);
            K.pop(tl, g, r[0] - 0.15);
          });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
