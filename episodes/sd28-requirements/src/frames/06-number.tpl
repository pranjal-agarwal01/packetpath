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
          // Put a number on each, like the feed loads in under a second. You can't design for 'fast'.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var num = el("g", {}, svg);
          K.card(num, 540, 1150, 520, 200, null, { lit: true });
          K.txt(num, 540, 1105, "FEED LOAD TIME", "lab mid");
          K.txt(num, 540, 1195, "< 1 SECOND", "k-num");
          K.popIn(tl, num, C.number - 0.15);
          var vague = K.txt(svg, 540, 1390, "\"FAST\"", "k-num-d");
          K.reveal(tl, vague, C.design - 0.2);
          K.strike(tl, svg, 430, 650, 1372, C.fast - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
