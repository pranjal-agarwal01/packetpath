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
          // They all go to the database to rebuild the same value at once. That's a stampede.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var cr = ST.crowd(svg, 130, 1050, 3, 7, 44);
          var lines = el("g", {}, svg);
          for (var i = 0; i < 7; i++) K.arrow(lines, [250, 1050 + i * 44], [690, 1200], "ln");
          K.reveal(tl, lines, C.database - 0.3, 0.4);
          var d = K.db(svg, 820, 1130, 90, 120, "DATABASE", true);
          K.pop(tl, K.txt(svg, 700, 1058, "THE SAME VALUE, MANY TIMES", "lab mid sm"), C.same - 0.15);
          K.punch(tl, d, C.once - 0.05, 1.08);
          K.popIn(tl, G.pill(svg, 540, 1470, "STAMPEDE", { align: "mid", size: 34, h: 60 }), C.stampede - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
