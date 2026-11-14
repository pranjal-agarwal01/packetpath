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
          // That solves sharing, but it's much slower, so it doesn't carry the bulk data.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var ok = el("g", {}, svg);
          K.check(ok, 200, 1100, 24);
          K.txt(ok, 245, 1110, "SAFE TO SHARE", "lab-fg");
          K.pop(tl, ok, C.sharing - 0.15);
          var rows = el("g", {}, svg);
          K.txt(rows, 150, 1250, "SYMMETRIC", "lab-fg");
          var m1 = K.meter(rows, 420, 1240, 480, 1);
          K.txt(rows, 150, 1350, "ASYMMETRIC", "lab-fg");
          var m2 = K.meter(rows, 420, 1340, 480, 0.08);
          K.txt(rows, 940, 1215, "SPEED", "lab end sm");
          K.pop(tl, rows, C.slower - 0.2);
          K.pop(tl, G.pill(svg, 540, 1470, "NOT FOR BULK DATA", { align: "mid", size: 28, h: 50, outline: true }), C.bulk - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
