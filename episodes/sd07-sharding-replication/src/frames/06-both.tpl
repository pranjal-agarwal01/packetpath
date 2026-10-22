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
          // Each shard holds less and takes its own writes; big systems copy each shard too.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var SX = [300, 780];
          var reps = el("g", { opacity: 0 }, top);
          SX.forEach(function (x, k) {
            DB.seg(reps, [x, 1286], [x - 80, 1312], "dash");
            DB.seg(reps, [x, 1286], [x + 80, 1312], "dash");
            DB.cyl(reps, x - 80, 1318, 80, 64, { rows: 1 });
            DB.cyl(reps, x + 80, 1318, 80, 64, { rows: 1 });
          });
          SX.forEach(function (x, k) { DB.cyl(top, x, 1110, 140, 150, { inner: k ? "N–Z" : "A–M" }); });
          [0, 1, 2, 3].forEach(function (k) {
            DB.travel(tl, req, [SX[k % 2], 1010], [[[SX[k % 2], 1100], 0.35]], C.writes - 0.1 + k * 0.22);
          });
          var spread = G.pill(svg, 540, 1462, "WRITES SPREAD OUT", { align: "mid", size: 28 });
          DB.pop(tl, spread, C.spread - 0.1);
          tl.fromTo(reps, { opacity: 0, y: -24 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out", immediateRender: false }, C.copy - 0.15);
          tl.fromTo(spread, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, C.copy - 0.2);
          var both = G.pill(svg, 540, 1462, "SPLIT, THEN COPY EACH PIECE", { align: "mid", size: 28 });
          DB.pop(tl, both, C.copy);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
