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
          // Popularity comes from search logs. A batch job counts queries, say every hour, and rebuilds those lists.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var logs = el("g", {}, svg);
          [0, 1, 2].forEach(function (k) { K.page(logs, 200 + k * 30, 1130 + k * 18, { w: 100, h: 130, lit: k === 2 }); });
          K.txt(logs, 230, 1270, "SEARCH LOGS", "lab-fg mid sm");
          K.pop(tl, logs, C.logs - 0.25);
          var job = K.card(svg, 540, 1150, 200, 100, "COUNT", { lit: true, size: 28 });
          var a1 = K.arrow(svg, [320, 1150], [430, 1150]);
          K.drawArrow(tl, a1, C.batch - 0.1, 0.3);
          K.pop(tl, job, C.counts - 0.25);
          var t = el("g", {}, svg);
          AC.node(t, 860, 1100, "s", true);
          AC.node(t, 800, 1210, "y", false);
          AC.node(t, 920, 1210, "e", false);
          K.seg(t, [845, 1126], [815, 1183], "ln");
          K.seg(t, [875, 1126], [905, 1183], "ln");
          var a2 = K.arrow(svg, [650, 1150], [760, 1150]);
          K.drawArrow(tl, a2, C.rebuilds - 0.15, 0.3);
          K.pop(tl, t, C.rebuilds - 0.05);
          K.popIn(tl, G.pill(svg, 540, 1380, "SAY, EVERY HOUR", { align: "mid", size: 26, h: 46, outline: true }), C.hour - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
