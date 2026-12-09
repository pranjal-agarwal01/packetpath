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
          // Hook (and the cover): a celebrity with fifty million followers posts once. Whose feed gets it, and when?
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var star = el("g", {}, svg);
          K.person(star, 540, 1060, 1);
          K.txt(star, 540, 1170, "CELEBRITY", "lab-fg mid");
          var fol = el("g", {}, svg);
          [200, 320, 440, 640, 760, 880].forEach(function (x) { K.person(fol, x, 1300, 0.55, true); });
          K.txt(fol, 540, 1316, "…", "lab mid");
          var p = G.pill(svg, 540, 1430, "50M FOLLOWERS", { align: "mid", size: 30, h: 54 });
          K.punch(tl, star, C.posts - 0.05, 1.06);
          K.punch(tl, p, C.fifty - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
