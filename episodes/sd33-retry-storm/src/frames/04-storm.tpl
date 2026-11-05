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
          // It slows down more, more requests fail, and they retry too. That's a retry storm.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var a = RS.node(svg, 540, 1060, "SLOWER"), b = RS.node(svg, 790, 1300, "MORE FAIL"), c = RS.node(svg, 290, 1300, "MORE RETRIES");
          var ab = K.arrow(svg, [610, 1085], [740, 1265]), bc = K.arrow(svg, [690, 1300], [430, 1300]), ca = K.arrow(svg, [320, 1270], [470, 1090]);
          K.pop(tl, a, C.slows - 0.15);
          K.drawArrow(tl, ab, C.more - 0.2, 0.3);
          K.pop(tl, b, C.fail - 0.15);
          K.drawArrow(tl, bc, C.retry - 0.3, 0.3);
          K.pop(tl, c, C.retry - 0.05);
          K.drawArrow(tl, ca, C.retry + 0.3, 0.3);
          K.popIn(tl, G.pill(svg, 540, 1450, "RETRY STORM", { align: "mid", size: 32, h: 58 }), C.storm - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
