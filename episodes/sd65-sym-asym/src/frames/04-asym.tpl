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
          // Asymmetric means a key pair. Anyone can lock with the public key. Only the private key unlocks.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var pub = el("g", {}, svg);
          K.key(pub, 200, 1080, 1.3);
          K.txt(pub, 200, 1150, "PUBLIC", "lab-fg mid");
          var pri = el("g", {}, svg);
          K.key(pri, 880, 1080, 1.3);
          K.txt(pri, 880, 1150, "PRIVATE", "lab-fg mid");
          K.pop(tl, pub, C.pair - 0.2);
          K.pop(tl, pri, C.pair + 0.1);
          var b = EN.box(svg, 540, 1300);
          var a1 = K.arrow(svg, [240, 1190], [450, 1270]);
          var a2 = K.arrow(svg, [630, 1270], [840, 1190]);
          K.drawArrow(tl, a1, C.lock - 0.15);
          K.pop(tl, b, C.lock - 0.05);
          K.pop(tl, K.txt(svg, 280, 1420, "ANYONE CAN LOCK", "lab mid sm"), C.anyone - 0.15);
          K.drawArrow(tl, a2, C.unlocks - 0.2);
          K.pop(tl, K.txt(svg, 800, 1420, "ONLY THIS UNLOCKS", "lab-fg mid sm"), C.only - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
