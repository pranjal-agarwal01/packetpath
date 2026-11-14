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
          // A million photos times two megabytes is two million megabytes. That's two terabytes.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var s = K.card(svg, 540, 1210, 800, 300, null, { lit: true });
          K.txt(svg, 170, 1130, "1,000,000 × 2 MB", "k-code");
          var a = K.txt(svg, 170, 1210, "= 2,000,000 MB", "k-code-d");
          K.reveal(tl, a, C.million2 - 0.2);
          var b = K.txt(svg, 720, 1300, "= 2 TB", "k-num mid");
          K.popIn(tl, b, C.terabytes - 0.2);
          var t = PS.total(svg, "2 TB", true);
          K.reveal(tl, t, C.terabytes);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
