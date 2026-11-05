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
          // Next, per second: a day is about a hundred thousand seconds, so two hundred posts a second.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var s = K.card(svg, 540, 1220, 800, 360, null, { lit: true });
          K.txt(svg, 540, 1090, "PER SECOND", "lab-fg mid");
          var a = ES.line(svg, 1170, "20M posts a day", null);
          var b = ES.line(svg, 1240, "÷ 100,000 s in a day", null);
          var r = ES.line(svg, 1320, " ", "≈ 200 posts / s");
          K.txt(svg, 540, 1450, "(86,400 s, ROUNDED UP)", "lab mid sm");
          K.pop(tl, b, C.hundred - 0.2);
          K.popIn(tl, r, C.two - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
