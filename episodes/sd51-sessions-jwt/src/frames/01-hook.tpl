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
          // Hook (and the cover): sessions or JWTs? Pick wrong, and your stolen token works until it expires.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var a = K.card(svg, 320, 1170, 340, 280, null, { lit: true });
          K.txt(a, 320, 1080, "SESSION", "lab-fg mid");
          K.db(a, 320, 1140, 70, 80, null, false);
          var b = K.card(svg, 760, 1170, 340, 280, null, { lit: true });
          K.txt(b, 760, 1080, "JWT", "lab-fg mid");
          JW.token(b, 760, 1190, 260, false);
          var q = G.pill(svg, 540, 1420, "STOLEN? WORKS UNTIL IT EXPIRES", { align: "mid", size: 26, h: 50 });
          K.punch(tl, a, C.sessions - 0.05, 1.05);
          K.punch(tl, b, C.jwts - 0.05, 1.05);
          K.punch(tl, q, C.stolen - 0.05, 1.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
