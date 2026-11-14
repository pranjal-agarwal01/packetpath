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
          // A spinning disk seek is around ten milliseconds, so random reads there hurt.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var d = LT.disk(svg, 470, 1070);
          K.txt(svg, 540, 1210, "SPINNING DISK · SEEK", "lab-fg mid");
          K.pop(tl, d, C.disk - 0.2);
          tl.fromTo(d.arm, { rotation: 0, svgOrigin: "620 1150" }, { rotation: -14, svgOrigin: "620 1150", duration: 0.6, ease: "power2.inOut", immediateRender: false }, K.at(C.seek - 0.1));
          var n = K.txt(svg, 540, 1300, "≈ 10 ms", "k-num");
          K.popIn(tl, n, C.ten - 0.12);
          var ru = LT.ruler(svg, 1390);
          ru.mark(100, "lt-mark-d");
          ru.mark(1e5, "lt-mark-d");
          ru.mark(5e5, "lt-mark-d");
          var m = ru.mark(1e7);
          K.pop(tl, m, C.milliseconds - 0.15);
          K.txt(svg, 930, 1478, "APPROXIMATE", "lab end sm");
          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
