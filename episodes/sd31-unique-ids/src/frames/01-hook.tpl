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
          // Hook (and the cover): your tweet's ID never came from a central counter; it is 64 bits.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.txt(svg, 540, 1060, "YOUR TWEET'S ID", "lab-fg mid");
          var b = SF.bar(svg, 1150);
          var n64 = K.txt(svg, 540, 1270, "64 BITS", "k-num");
          var cc = el("g", {}, svg);
          K.card(cc, 540, 1400, 440, 80, "CENTRAL COUNTER", { dash: true });
          K.cross(cc, 760, 1360, 20);
          K.punch(tl, cc, C.counter - 0.05, 1.05);
          K.punch(tl, b, C.sixtyfour - 0.05, 1.03);
          K.punch(tl, n64, C.bits - 0.05, 1.08);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
