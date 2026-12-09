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
          // Microservices split by feature. Each owns its data and deploys alone.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var sv = el("g", {}, svg), dbs = el("g", {}, svg);
          MS.FEATS.forEach(function (f, i) {
            var x = 220 + i * 320;
            K.card(sv, x, 1040, 240, 90, f, { lit: true, size: 26 });
            K.seg(dbs, [x, 1085], [x, 1130], "ln");
            K.db(dbs, x, 1150, 60, 70);
          });
          K.pop(tl, sv, C.split - 0.15);
          K.pop(tl, dbs, C.data - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1420, "EACH DEPLOYS ALONE", { align: "mid", size: 28, h: 52 }), C.alone - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
