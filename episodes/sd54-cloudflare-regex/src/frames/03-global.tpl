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
          // Rule changes could go to every server worldwide in seconds. This one did.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var r = K.card(svg, 540, 1030, 300, 70, "RULE", { lit: true, size: 26 });
          var row = CF.fleet(svg, 540, 1250, 7, 120, 46);
          var arrows = el("g", {}, svg);
          row.forEach(function (s, i) {
            var x = 540 - 3 * 120 + i * 120;
            K.seg(arrows, [540, 1070], [x, 1190], "ln");
          });
          K.reveal(tl, arrows, C.every - 0.2, 0.4);
          row.forEach(function (s, i) { K.light(tl, s, C.seconds - 0.2 + i * 0.04); });
          K.pop(tl, G.pill(svg, 540, 1430, "EVERYWHERE, IN SECONDS", { align: "mid", size: 26, h: 46 }), C.did - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
