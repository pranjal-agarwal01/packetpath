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
          // Hook (and the cover): never rank a million players by counting rows.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var b = LB.board(svg, 260, 1030, 560, [["#1  ana", "9,820"], ["#2  raj", "9,610"], ["#3  kim", "9,455"],
            ["...", ""], ["#?  you", "4,210"]]);
          var me = b.rows[4];
          K.txt(svg, 540, 1392, "1,000,000 PLAYERS", "lab-fg mid");
          var pill = G.pill(svg, 540, 1450, "NOT BY COUNTING ROWS", { align: "mid", size: 30, h: 54 });
          K.punch(tl, me, C.rank - 0.05, 1.06);
          K.punch(tl, pill, C.counting - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
