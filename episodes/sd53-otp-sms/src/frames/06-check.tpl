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
          // You type the code. The server checks the hash and the timer, then deletes it, so it works once.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var box = el("g", {}, svg);
          K.card(box, 300, 1100, 380, 90, null, { lit: true });
          K.txt(box, 300, 1114, "482 913", "k-num");
          K.pop(tl, box, C.type - 0.15);
          var rows = el("g", {}, svg);
          [["HASH MATCHES", 1250, "hash"], ["TIMER NOT UP", 1340, "timer"]].forEach(function (r) {
            var g = el("g", {}, rows);
            K.check(g, 160, r[1], 20);
            K.txt(g, 200, r[1] + 10, r[0], "lab-fg");
            K.pop(tl, g, C[r[2]] - 0.15);
          });
          var del = el("g", {}, svg);
          K.card(del, 780, 1290, 280, 90, null, { dash: true });
          K.txt(del, 780, 1302, "HASH(CODE)", "k-code-d mid");
          K.strike(tl, del, 660, 900, 1290, C.deletes - 0.1);
          K.pop(tl, G.pill(svg, 540, 1480, "WORKS ONCE", { align: "mid", size: 30, h: 54 }), C.once - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
