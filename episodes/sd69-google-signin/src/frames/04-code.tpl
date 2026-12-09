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
          // Google sends you back with a one-time code.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var g = GS.google(svg, 230, 1110);
          var b = K.browser(svg, 850, 1110, 240, 170, "THE APP");
          var ar = K.arrow(svg, [370, 1110], [710, 1110]);
          K.drawArrow(tl, ar, C.back - 0.15);
          var tk = K.card(svg, 540, 1040, 170, 64, "CODE", { lit: true, size: 28, rx: 32 });
          K.popIn(tl, tk, C.onetime - 0.1);
          K.pop(tl, G.pill(svg, 540, 1380, "ONE USE · EXPIRES FAST", { align: "mid", size: 28, h: 52, outline: true }), C.code - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
