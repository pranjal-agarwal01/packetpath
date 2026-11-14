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
          // Hook (and the cover): never send a shared key in the open; HTTPS uses two kinds of encryption.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var bad = el("g", {}, svg);
          K.person(bad, 170, 1110, 0.7);
          K.person(bad, 910, 1110, 0.7);
          K.arrow(bad, [250, 1110], [830, 1110], "ln");
          K.key(bad, 540, 1090, 1.1);
          K.cross(bad, 640, 1060, 20);
          K.txt(bad, 540, 1180, "KEY SENT IN THE OPEN", "lab mid sm");
          var two = el("g", {}, svg);
          K.card(two, 330, 1360, 340, 110, "SYMMETRIC", { lit: true, size: 30 });
          K.card(two, 750, 1360, 340, 110, "ASYMMETRIC", { lit: true, size: 30 });
          K.txt(svg, 540, 1480, "HTTPS USES BOTH", "lab-fg mid");
          K.punch(tl, bad, C.open - 0.05, 1.04);
          K.punch(tl, two, C.two - 0.05, 1.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
