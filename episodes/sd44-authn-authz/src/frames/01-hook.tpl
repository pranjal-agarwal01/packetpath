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
          // Hook (and the cover): logged in doesn't mean allowed; two checks.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var a = K.card(svg, 290, 1150, 440, 170, null, { lit: true });
          K.txt(a, 290, 1140, "AUTHENTICATION", "lab-fg mid");
          K.txt(a, 290, 1190, "WHO ARE YOU?", "lab mid sm");
          var b = K.card(svg, 790, 1150, 440, 170, null, { lit: true });
          K.txt(b, 790, 1140, "AUTHORIZATION", "lab-fg mid");
          K.txt(b, 790, 1190, "WHAT CAN YOU DO?", "lab mid sm");
          var p = G.pill(svg, 540, 1340, "LOGGED IN ≠ ALLOWED", { align: "mid", size: 32, h: 58 });
          K.txt(svg, 540, 1440, "TWO CHECKS, NOT ONE", "lab mid");
          K.punch(tl, p, C.allowed - 0.05, 1.06);
          K.punch(tl, a, C.authentication - 0.05, 1.05);
          K.punch(tl, b, C.authorization - 0.05, 1.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
