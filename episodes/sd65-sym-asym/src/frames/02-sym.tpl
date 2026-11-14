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
          // Symmetric means one key locks and unlocks. It's fast, so it handles the bulk of your data.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var k = K.key(svg, 200, 1150, 1.5);
          K.pop(tl, k, C.key - 0.15);
          var a1 = K.arrow(svg, [290, 1150], [420, 1150]);
          var b = EN.box(svg, 540, 1150);
          var a2 = K.arrow(svg, [660, 1150], [790, 1150]);
          var k2 = K.key(svg, 880, 1150, 1.5);
          K.drawArrow(tl, a1, C.locks - 0.15);
          K.pop(tl, b, C.locks - 0.1);
          K.drawArrow(tl, a2, C.unlocks - 0.15);
          K.pop(tl, k2, C.unlocks - 0.05);
          K.pop(tl, K.txt(svg, 540, 1260, "THE SAME KEY BOTH WAYS", "lab-fg mid"), C.one + 0.2);
          K.popIn(tl, G.pill(svg, 540, 1400, "FAST · BULK DATA (E.G. AES)", { align: "mid", size: 28, h: 52 }), C.fast - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
