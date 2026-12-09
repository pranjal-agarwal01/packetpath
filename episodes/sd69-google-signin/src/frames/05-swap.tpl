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
          // The app's server trades that code, plus its secret, for tokens.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var s = K.server(svg, 220, 1060, 110, "APP SERVER");
          var g = GS.google(svg, 850, 1110);
          var a1 = K.arrow(svg, [370, 1070], [720, 1070]);
          K.drawArrow(tl, a1, C.trades - 0.1);
          K.reveal(tl, K.txt(svg, 545, 1040, "CODE + SECRET", "lab-fg mid sm"), C.secret - 0.2);
          var a2 = K.arrow(svg, [720, 1150], [370, 1150]);
          K.drawArrow(tl, a2, C.tokens - 0.25);
          K.reveal(tl, K.txt(svg, 545, 1200, "TOKENS", "lab-fg mid"), C.tokens - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
