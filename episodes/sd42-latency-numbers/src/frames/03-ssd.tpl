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
          // An SSD random read takes about a hundred microseconds. That's roughly a thousand times slower.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var s = LT.ssd(svg, 540, 1080);
          K.txt(svg, 540, 1190, "SSD · RANDOM READ", "lab-fg mid");
          K.pop(tl, s, C.ssd - 0.2);
          var n = K.txt(svg, 540, 1290, "≈ 100 µs", "k-num");
          K.popIn(tl, n, C.hundred - 0.12);
          var ru = LT.ruler(svg, 1380);
          ru.mark(100, "lt-mark-d");
          var m = ru.mark(1e5);
          K.pop(tl, m, C.microseconds - 0.15);
          var br = el("g", {}, svg);
          var a = LT.xAt(100), b = LT.xAt(1e5);
          el("path", { d: "M" + a + " 1322V1310H" + b + "V1322", class: "ln-fg" }, br);
          K.fade(tl, n, C.thousand - 0.3, 1, 0, 0.25);
          var big = K.txt(svg, 540, 1290, "≈ 1,000× SLOWER", "k-num");
          K.popIn(tl, big, C.thousand - 0.1);
          K.pop(tl, br, C.thousand - 0.15);
          K.txt(svg, 930, 1478, "APPROXIMATE", "lab end sm");
          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
