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
          // Hook (and the cover): finding one user in ten million rows can mean reading every row. An index fixes that.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var t = IX.table(svg, 200, 995, 680, 9);
          var hit = el("rect", { x: 200, y: 1131, width: 680, height: 24, rx: 6, class: "pill" }, svg);
          K.txt(svg, 540, 1330, "10,000,000 ROWS", "lab-fg mid");
          var p = G.pill(svg, 540, 1420, "AN INDEX FIXES THAT", { align: "mid", size: 30, h: 54 });
          K.punch(tl, hit, C.user - 0.05, 1.04);
          K.punch(tl, t, C.every - 0.05, 1.03);
          K.punch(tl, p, C.index - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
