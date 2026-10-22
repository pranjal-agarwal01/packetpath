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
          // Every copy still holds everything, and writes still land on one primary.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var XS = [260, 540, 820], TOPY = 1210;
          DB.seg(lines, [260, 1086], [260, TOPY - 22], "ln-dim");
          DB.card(top, 260, 1050, 170, 72, "WRITES");
          var cs = XS.map(function (x, k) { return DB.cyl(top, x, TOPY, 130, 130, { label: k ? "COPY" : "PRIMARY", rows: 3, dimLabel: k > 0 }); });
          cs.forEach(function (c, k) { DB.lightRows(tl, c, C.everything - 0.1 + k * 0.12); });
          [0, 1, 2].forEach(function (k) {
            DB.travel(tl, req, [260, 1090], [[[260, TOPY - 10], 0.4]], C.writes - 0.1 + k * 0.3);
          });
          var one = G.pill(svg, 540, 1462, "WRITES: ONE PRIMARY", { align: "mid", size: 28 });
          DB.pop(tl, one, C.primary - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
