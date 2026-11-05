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
          // First idea: a database table of scores. With an index on score, the top ten is quick.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var t = LB.board(svg, 200, 1030, 680, [["player", "score", "k-code-d"], ["ana", "9820"], ["raj", "9610"], ["kim", "9455"]], { lh: 52 });
          var idx = G.pill(svg, 540, 1324, "INDEX ON score", { align: "mid", size: 26, h: 46, outline: true });
          K.pop(tl, idx, C.index - 0.15);
          var q = K.txt(svg, 540, 1400, "ORDER BY score DESC LIMIT 10", "k-code mid", 28);
          K.pop(tl, q, C.top - 0.2);
          var ok = el("g", {}, svg);
          K.check(ok, 430, 1452, 18);
          K.txt(ok, 462, 1462, "TOP 10: QUICK", "lab-fg");
          K.pop(tl, ok, C.quick - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
