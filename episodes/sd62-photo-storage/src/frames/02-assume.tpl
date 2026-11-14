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
          // Start with an assumption, said out loud: each photo is about two megabytes.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.txt(svg, 540, 1060, "ASSUMPTION, SAID OUT LOUD", "lab-fg mid");
          var p = PS.photo(svg, 360, 1220, 1.6);
          K.pop(tl, p, C.photo - 0.2);
          var n = K.txt(svg, 720, 1240, "≈ 2 MB", "k-num");
          K.popIn(tl, n, C.two - 0.12);
          K.txt(svg, 720, 1300, "EACH ORIGINAL", "lab mid sm");

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
