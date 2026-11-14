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
          // Now multiply. A million users, one kilobyte each, is about one gigabyte.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var a = el("g", {}, svg);
          K.person(a, 230, 1150, 0.8);
          K.txt(a, 230, 1270, "1 MILLION USERS", "lab-fg mid");
          K.pop(tl, a, C.million - 0.15);
          var x = K.txt(svg, 430, 1170, "×", "k-num");
          var b = el("g", {}, svg);
          K.page(b, 600, 1150, { lit: true, w: 100, h: 120 });
          K.txt(b, 600, 1270, "1 KB EACH", "lab-fg mid");
          K.pop(tl, x, C.kilobyte - 0.3);
          K.pop(tl, b, C.kilobyte - 0.15);
          var eq = el("g", {}, svg);
          K.txt(eq, 760, 1170, "=", "k-num");
          K.db(eq, 880, 1110, 70, 90, "≈ 1 GB", true);
          K.pop(tl, eq, C.gigabyte - 0.15);
          K.pop(tl, K.txt(svg, 540, 1440, "10⁶ × 10³ = 10⁹ BYTES", "k-code-d mid"), C.gigabyte + 0.3);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
