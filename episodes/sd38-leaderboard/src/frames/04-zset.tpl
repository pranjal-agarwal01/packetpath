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
          // Instead, keep a sorted set in Redis. It holds every player in score order, in memory.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.txt(svg, 540, 1060, "REDIS SORTED SET", "lab-fg mid");
          var b = LB.board(svg, 300, 1090, 460, [["9820", "ana"], ["9610", "raj"], ["9455", "kim"], ["...", ""]], { lh: 52 });
          K.pop(tl, b, C.sorted - 0.15);
          var ord = el("g", {}, svg);
          K.arrow(ord, [815, 1130], [815, 1290]);
          K.txt(ord, 836, 1215, "BY SCORE", "lab-fg sm");
          K.pop(tl, ord, C.order - 0.15);
          K.pop(tl, G.pill(svg, 540, 1420, "IN MEMORY", { align: "mid", size: 30, h: 54 }), C.memory - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
