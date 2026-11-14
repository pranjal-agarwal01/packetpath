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
          // A network round trip inside one data center is about half a millisecond.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var a = K.server(svg, 330, 1040, 90, null);
          var b = K.server(svg, 750, 1040, 90, null);
          var go = K.arrow(svg, [420, 1060], [660, 1060]);
          var back = K.arrow(svg, [660, 1110], [420, 1110]);
          K.txt(svg, 540, 1200, "ONE DATA CENTER · THERE AND BACK", "lab-fg mid");
          K.drawArrow(tl, go, C.round - 0.2, 0.35);
          K.drawArrow(tl, back, C.trip - 0.1, 0.35);
          var n = K.txt(svg, 540, 1290, "≈ 0.5 ms", "k-num");
          K.popIn(tl, n, C.half - 0.12);
          var ru = LT.ruler(svg, 1380);
          ru.mark(100, "lt-mark-d");
          ru.mark(1e5, "lt-mark-d");
          var m = ru.mark(5e5);
          K.pop(tl, m, C.millisecond - 0.15);
          K.txt(svg, 930, 1478, "APPROXIMATE", "lab end sm");
          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
