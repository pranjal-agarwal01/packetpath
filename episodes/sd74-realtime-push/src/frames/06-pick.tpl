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
          // Pick the simplest that fits: one-way updates, SSE; two-way, WebSockets.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var r1 = el("g", {}, svg);
          el("rect", { x: 140, y: 1012, width: 800, height: 100, rx: 14, class: "card-fg" }, r1);
          K.txt(r1, 180, 1072, "ONE-WAY UPDATES", "lab");
          K.txt(r1, 900, 1072, "SSE", "lab-fg end");
          K.pop(tl, r1, C.oneway - 0.15);
          var r2 = el("g", {}, svg);
          el("rect", { x: 140, y: 1152, width: 800, height: 100, rx: 14, class: "card-fg" }, r2);
          K.txt(r2, 180, 1212, "TWO-WAY", "lab");
          K.txt(r2, 900, 1212, "WEBSOCKETS", "lab-fg end");
          K.pop(tl, r2, C.twoway - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1380, "THE SIMPLEST THAT FITS", { align: "mid", size: 30, h: 54 }), C.fits - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
