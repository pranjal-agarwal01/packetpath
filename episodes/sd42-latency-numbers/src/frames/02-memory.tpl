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
          // First, memory. One read from main memory takes about a hundred nanoseconds.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var r = LT.ram(svg, 540, 1090);
          K.txt(svg, 540, 1190, "MAIN MEMORY (RAM)", "lab-fg mid");
          K.pop(tl, r, C.memory - 0.2);
          var n = K.txt(svg, 540, 1290, "≈ 100 ns", "k-num");
          K.popIn(tl, n, C.hundred - 0.12);
          var ru = LT.ruler(svg, 1380);
          var m = ru.mark(100);
          K.pop(tl, m, C.nanoseconds - 0.15);
          K.txt(svg, 930, 1478, "APPROXIMATE", "lab end sm");
          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
