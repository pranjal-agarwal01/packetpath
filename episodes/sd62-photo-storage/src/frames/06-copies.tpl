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
          // Keep three copies, so one dead disk loses nothing. That brings you to about six terabytes.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var disks = [];
          [300, 540, 780].forEach(function (x, i) {
            var d = K.db(svg, x, 1050, 70, 110, "COPY " + (i + 1), true);
            disks.push(d);
            K.pop(tl, d, C.three - 0.2 + i * 0.15);
          });
          var x = K.cross(svg, 300, 1060, 22);
          K.popIn(tl, x, C.dead - 0.12);
          K.fade(tl, disks[0], C.dead, 1, 0.35, 0.3);
          K.txt(svg, 540, 1330, "2.1 TB × 3", "k-code-d mid");
          var t0 = PS.total(svg, "2.1 TB", true);
          K.fade(tl, t0, C.six - 0.2, 1, 0, 0.12);
          var t = el("g", {}, svg);
          PS.total(t, "≈ 6 TB", true);
          K.reveal(tl, t, C.six - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
