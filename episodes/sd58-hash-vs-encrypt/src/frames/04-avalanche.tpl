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
          // Same input, same hash. Change one letter, and the hash looks completely different.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var r1 = el("g", {}, svg);
          K.txt(r1, 170, 1100, "hello", "k-code");
          K.txt(r1, 910, 1100, "2cf24d…9824", "k-code end");
          var r2 = el("g", {}, svg);
          K.txt(r2, 170, 1170, "hello", "k-code");
          K.txt(r2, 910, 1170, "2cf24d…9824", "k-code end");
          K.pop(tl, r1, C.same - 0.2);
          K.pop(tl, r2, C.hash - 0.2);
          var r3 = el("g", {}, svg);
          K.txt(r3, 170, 1330, "hellO", "k-code");
          K.txt(r3, 910, 1330, "04a6f5…b770", "k-code end");
          K.pop(tl, r3, C.letter - 0.2);
          K.popIn(tl, G.pill(svg, 540, 1430, "ONE LETTER, NEW HASH", { align: "mid", size: 26, h: 46 }), C.different - 0.2);
          K.txt(svg, 170, 1478, "SHA-256, SHORTENED", "lab sm");

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
