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
          // Hook (and the cover): two kinds of requirements, and most people stop at the first.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var f = K.card(svg, 325, 1170, 380, 210, null, { lit: true });
          K.txt(f, 325, 1160, "FUNCTIONAL", "lab-fg mid");
          K.txt(f, 325, 1210, "WHAT IT DOES", "lab mid sm");
          K.check(f, 490, 1090, 18);
          var n = K.card(svg, 755, 1170, 380, 210, null, { dash: true });
          K.txt(n, 755, 1160, "NON-FUNCTIONAL", "lab-fg mid");
          K.txt(n, 755, 1210, "HOW WELL", "lab mid sm");
          K.qmark(n, 920, 1090, 20);
          var stop = G.pill(svg, 540, 1450, "DON'T STOP AT THE FIRST", { align: "mid", size: 30, h: 54 });
          K.punch(tl, f, C.two - 0.05, 1.04);
          K.punch(tl, n, C.kinds - 0.05, 1.04);
          K.punch(tl, stop, C.stop - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
