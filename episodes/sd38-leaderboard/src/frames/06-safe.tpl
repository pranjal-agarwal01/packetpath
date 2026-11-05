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
          // Still write scores to a database, so you can rebuild the set if Redis loses it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var game = K.server(svg, 200, 1220, 80, "GAME");
          var r = K.card(svg, 740, 1100, 300, 100, "REDIS", { lit: true });
          var d = el("g", {}, svg);
          K.db(d, 740, 1300, 80, 70, "DATABASE", true);
          var a1 = K.arrow(svg, [270, 1190], [580, 1110]), a2 = K.arrow(svg, [270, 1240], [650, 1320]);
          K.drawArrow(tl, a2, C.write - 0.15, 0.4);
          K.pop(tl, d, C.database - 0.25);
          var rb = el("g", {}, svg);
          K.arrow(rb, [850, 1280], [850, 1160]);
          K.txt(rb, 866, 1228, "REBUILD", "lab-fg sm");
          K.pop(tl, rb, C.rebuild - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
