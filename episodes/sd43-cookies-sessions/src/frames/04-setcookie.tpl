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
          // It sends that ID back in a Set-Cookie header, and your browser saves it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var b = K.browser(svg, 230, 1300, 240, 170, "YOUR BROWSER");
          K.server(svg, 850, 1060, 80, null);
          var h = CK.header(svg, 490, 1130, "Set-Cookie: sid=7f3a9c2e", 520);
          K.pop(tl, h, C.sends - 0.15);
          K.punch(tl, h, C.header - 0.05, 1.05);
          var a = K.arrow(svg, [400, 1175], [300, 1205]);
          K.drawArrow(tl, a, C.browser - 0.3, 0.3);
          var ck = CK.cookie(svg, 230, 1310, 46, null);
          K.popIn(tl, ck, C.browser);
          K.pop(tl, G.pill(svg, 690, 1310, "SAVED", { align: "mid", size: 30, h: 54 }), C.saves - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
