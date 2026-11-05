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
          // Hook (and the cover): every request your browser sends is made of only four parts.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var b = K.browser(svg, 230, 1170, 230, 170, "BROWSER");
          var a = K.arrow(svg, [360, 1170], [430, 1170]);
          var req = K.sheet(svg, 460, 1040, 480, [{ t: "1  ??????" }, { t: "2  ??????" }, { t: "3  ??????" }, { t: "4  ??????" }], { lh: 56 });
          K.txt(svg, 700, 1352, "REQUEST", "lab mid");
          var four = G.pill(svg, 540, 1450, "ONLY FOUR PARTS", { align: "mid", size: 30, h: 54 });
          K.punch(tl, req, C.four - 0.05, 1.03);
          K.punch(tl, four, C.parts - 0.05, 1.06);
          K.punch(tl, b, C.browser - 0.05, 1.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
