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
          // Adding points, the top ten, and any player's rank are each one fast command.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          [[C.points, "ZINCRBY board 50 ana", "ADD POINTS"], [C.top, "ZREVRANGE board 0 9", "TOP TEN"],
           [C.rank, "ZREVRANK board ana", "ANY RANK"]].forEach(function (r, k) {
            var g = el("g", {}, svg), y = 1080 + k * 110;
            K.txt(g, 160, y, r[2], "lab sm");
            K.txt(g, 160, y + 44, r[1], "k-code");
            K.pop(tl, g, r[0] - 0.2);
          });
          K.popIn(tl, G.pill(svg, 540, 1440, "O(log N) EACH: FAST", { align: "mid", size: 30, h: 54 }), C.fast - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
