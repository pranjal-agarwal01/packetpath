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
          // Encryption locks data with a key. With the key, you can turn it back into the original.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var a = HE.data(svg, 200, 1100, "hello");
          var lk = K.lock(svg, 540, 1100, 1.1);
          var b = HE.data(svg, 880, 1100, "q7#Vz…", false);
          var go = K.arrow(svg, [320, 1100], [490, 1100]);
          var go2 = K.arrow(svg, [590, 1100], [760, 1100]);
          K.drawArrow(tl, go, C.locks - 0.15, 0.3);
          K.drawArrow(tl, go2, C.locks + 0.1, 0.3);
          var k = K.key(svg, 540, 1210, 1);
          K.pop(tl, k, C.key - 0.15);
          var back = K.arrow(svg, [760, 1330], [320, 1330]);
          K.drawArrow(tl, back, C.back - 0.2, 0.6);
          var orig = HE.data(svg, 200, 1420, "hello");
          K.pop(tl, orig, C.original - 0.2);
          K.txt(svg, 880, 1430, "SAME KEY, OR ITS PAIR", "lab end sm");

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
