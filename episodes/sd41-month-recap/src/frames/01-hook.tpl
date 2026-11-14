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
          // Hook (and the cover): five ideas for a design interview, one month in one minute.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = G.pill(svg, 540, 1050, "5 IDEAS · 1 MONTH · 1 MINUTE", { align: "mid", size: 28, h: 52 });
          var row = el("g", {}, svg);
          [["DNS", 1], ["BALANCE", 2], ["CACHE", 3], ["QUEUE", 4], ["SHARD", 5]].forEach(function (r, i) {
            RC.tile(row, 180 + i * 180, 1210, r[1], r[0], true);
          });
          K.txt(svg, 540, 1440, "BEFORE YOUR DESIGN INTERVIEW", "lab-fg mid");
          K.punch(tl, row, C.five - 0.05, 1.05);
          K.punch(tl, top, C.month - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
