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
          // Minutes 5-10: a quick estimate. Requests per second and storage, round numbers.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var b = IP.bar(svg, 1080, 1);
          IP.fill(tl, b, C.estimate - 0.15);
          function est(x, title, icon) {
            var g = el("g", {}, svg);
            el("rect", { x: x, y: 1205, width: 340, height: 170, rx: 12, class: "card-fg" }, g);
            el("text", { x: x + 170, y: 1340, class: "bx-t" }, g).textContent = title;
            icon(g, x + 170, 1265);
            return g;
          }
          var req = est(170, "REQUESTS / SEC", function (g, cx, cy) {
            [-34, 0, 34].forEach(function (dy, i) {
              el("path", { d: "M" + (cx - 60 + i * 8) + " " + (cy + dy * 0.7) + "H" + (cx + 44 - i * 8), class: "ln-fg" }, g);
              G.arrowHead(g, cx + 52 - i * 8, cy + dy * 0.7, 0);
            });
          });
          var sto = est(570, "STORAGE", function (g, cx, cy) {
            el("path", { d: "M" + (cx - 46) + " " + (cy - 26) + "V" + (cy + 26) + "A46 14 0 0 0 " + (cx + 46) + " " + (cy + 26) + "V" + (cy - 26), class: "cyl" }, g);
            el("ellipse", { cx: cx, cy: cy - 26, rx: 46, ry: 14, class: "cyl-top" }, g);
            el("path", { d: "M" + (cx - 46) + " " + (cy) + "A46 14 0 0 0 " + (cx + 46) + " " + cy, class: "cyl-band" }, g);
          });
          IP.pop(tl, req, C.requests - 0.1);
          IP.pop(tl, sto, C.storage - 0.1);
          var rough = G.pill(svg, 540, 1450, "ROUND NUMBERS ARE FINE", { align: "mid", size: 28, outline: true });
          IP.pop(tl, rough, C.round - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
