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
          // Hook (and the cover): nobody wants your exact number; they want your method.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var ex = K.card(svg, 325, 1170, 380, 220, null, { dash: true });
          K.txt(ex, 325, 1150, "231.48 / s", "k-code-d mid", 40);
          K.txt(ex, 325, 1220, "EXACT NUMBER", "lab mid sm");
          K.cross(ex, 490, 1080, 20);
          var me = K.card(svg, 755, 1170, 380, 220, null, { lit: true });
          K.txt(me, 755, 1150, "≈ 200 / s", "k-code mid", 40);
          K.txt(me, 755, 1220, "THE METHOD", "lab-fg mid sm");
          K.check(me, 920, 1080, 20);
          var how = G.pill(svg, 540, 1450, "SHOW HOW YOU GOT THERE", { align: "mid", size: 30, h: 54 });
          K.punch(tl, ex, C.exact - 0.05, 1.04);
          K.punch(tl, me, C.method - 0.05, 1.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
