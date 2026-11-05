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
          // Hook (and the cover): one wrong input took Amazon S3 down for hours.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var wrong = G.pill(svg, 540, 1050, "ONE WRONG INPUT", { align: "mid", size: 30, h: 54 });
          var b = S3.bucket(svg, 540, 1210, 1);
          K.cross(svg, 650, 1150, 24);
          K.txt(svg, 540, 1330, "AMAZON S3 · N. VIRGINIA", "lab-fg mid");
          K.txt(svg, 540, 1380, "DOWN FOR HOURS", "lab mid");
          K.txt(svg, 150, 1462, "FEB 28, 2017", "lab-fg");
          G.pill(svg, 930, 1453, "SOURCE: AWS SUMMARY", { align: "end", size: 22, h: 38, outline: true });
          K.punch(tl, wrong, C.wrong - 0.05, 1.06);
          K.punch(tl, b, C.s3 - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
