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
          // An index is a sorted copy of a column, pointing to each row.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var ix = K.sheet(svg, 150, 1030, 230, [{ t: "ADA" }, { t: "BEN" }, { t: "KIM" }, { t: "RAJ" }, { t: "ZOE" }], { lh: 50 });
          K.txt(ix, 265, 1005, "INDEX", "lab-fg mid sm");
          K.pop(tl, ix, C.sorted - 0.15);
          var t = el("g", {}, svg);
          ["RAJ", "ADA", "ZOE", "BEN", "KIM"].forEach(function (n, i) {
            el("rect", { x: 640, y: 1040 + i * 50, width: 300, height: 40, rx: 6, class: "card" }, t);
            K.txt(t, 660, 1070 + i * 50, n, "lab sm");
          });
          K.txt(t, 790, 1005, "TABLE", "lab mid sm");
          K.pop(tl, t, C.column - 0.15);
          var ps = el("g", {}, svg), map = [1, 3, 4, 0, 2];
          map.forEach(function (r, i) { K.arrow(ps, [395, 1075 + i * 50], [630, 1060 + r * 50], "ln"); });
          K.reveal(tl, ps, C.pointing - 0.1, 0.4);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
