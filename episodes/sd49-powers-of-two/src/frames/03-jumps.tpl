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
          // Every ten more powers of two, multiply by a thousand again: megabyte, gigabyte, terabyte.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var rs = [[10, "KB", "1 THOUSAND"], [20, "MB", "1 MILLION"], [30, "GB", "1 BILLION"], [40, "TB", "1 TRILLION"]].map(function (r, i) {
            return PW.rung(svg, 1060 + i * 120, r[0], r[1], r[2]);
          });
          K.pop(tl, rs[0], C.every - 0.15);
          K.pop(tl, K.txt(svg, 960, 1130, "×1000", "lab mid sm"), C.multiply - 0.15);
          K.pop(tl, rs[1], C.megabyte - 0.15);
          K.pop(tl, rs[2], C.gigabyte - 0.15);
          K.pop(tl, rs[3], C.terabyte - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
