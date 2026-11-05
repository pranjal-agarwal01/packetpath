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
          // One database counting up is simple, until every server is waiting on it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          K.db(top, 540, 1060, 80, 90, null, true);
          K.txt(top, 650, 1112, "1, 2, 3 ...", "k-code");
          var simple = G.pill(svg, 300, 1095, "SIMPLE", { align: "mid", size: 26, h: 46, outline: true });
          K.pop(tl, simple, C.simple - 0.15);
          var arrows = [[250, 500], [540, 540], [830, 580]].map(function (p) {
            return K.arrow(lines, [p[0], 1326], [p[1], 1196], "ln");
          });
          [250, 540, 830].forEach(function (x) { K.server(top, x, 1380, 62, null); });
          arrows.forEach(function (a, k) { K.drawArrow(tl, a, C.every - 0.2 + k * 0.08, 0.35); });
          var wait = el("g", {}, svg);
          [250, 540, 830].forEach(function (x) { G.pill(wait, x, 1466, "WAITING", { align: "mid", size: 22, h: 38, outline: true }); });
          K.pop(tl, wait, C.waiting - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
