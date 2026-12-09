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
          // The app sends your browser to Google, saying which app it is.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var b = K.browser(svg, 250, 1110, 260, 180, "YOUR BROWSER");
          var ar = K.arrow(svg, [400, 1110], [690, 1110]);
          K.drawArrow(tl, ar, C.sends - 0.1);
          var g = GS.google(svg, 830, 1110);
          K.pop(tl, g, C.google - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1400, "CLIENT ID = WHICH APP", { align: "mid", size: 28, h: 52 }), C.which - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
