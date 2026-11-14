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
          // Hook (and the cover): without one cookie, you'd log in on every single page.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var ck = CK.cookie(svg, 230, 1150, 70, "ONE COOKIE");
          var x = K.cross(svg, 290, 1095, 22);
          var pages = el("g", {}, svg);
          [460, 590, 720, 850].forEach(function (px) {
            K.page(pages, px, 1150, { w: 100, h: 130 });
            K.lock(pages, px, 1232, 0.5);
          });
          var q = G.pill(svg, 540, 1400, "LOG IN ON EVERY PAGE?", { align: "mid", size: 30, h: 54 });
          K.punch(tl, ck, C.cookie - 0.05, 1.08);
          K.punch(tl, pages, C.every - 0.05, 1.04);
          K.punch(tl, q, C.sessions - 0.05, 1.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
