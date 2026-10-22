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
          // Hook (and the cover): browser, CDN edge or origin server: who answers first?
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          QC.row(top, lines);
          var qs = [QC.BX, QC.EX, QC.OX].map(function (x) { return QC.qmark(svg, x, 1172); });
          var who = G.pill(svg, 540, 1070, "WHO ANSWERS FIRST?", { align: "mid", size: 30, h: 54 });
          QC.punch(tl, who, C.first - 0.05, 1.08);
          QC.punch(tl, qs[0], C.browser - 0.05);
          QC.punch(tl, qs[1], C.cdn - 0.05);
          QC.punch(tl, qs[2], C.server - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
