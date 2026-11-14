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
          // Your bank says approve and holds the amount. The answer travels back the same way.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var parties = CP.row(svg, 1120, [1, 2, 3]);
          var ok = G.pill(svg, 910, 1320, "APPROVED", { align: "mid", size: 28, h: 50 });
          K.popIn(tl, ok, C.approve - 0.12);
          var hold = G.pill(svg, 910, 1390, "HOLD ₹ 450", { align: "mid", size: 26, h: 46, outline: true });
          K.pop(tl, hold, C.holds - 0.15);
          var back = K.arrow(svg, [840, 1250], [200, 1250]);
          K.drawArrow(tl, back, C.back - 0.25, 0.8);
          var done = el("g", {}, svg);
          K.check(done, 130, 1310, 18);
          K.txt(done, 162, 1320, "ON SCREEN", "lab-fg");
          K.reveal(tl, done, C.way - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
