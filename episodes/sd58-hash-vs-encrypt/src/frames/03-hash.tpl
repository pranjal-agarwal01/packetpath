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
          // Hashing turns data into a fixed-length fingerprint. There's no key, and no way back.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var a = HE.data(svg, 200, 1130, "hello");
          var go = K.arrow(svg, [320, 1130], [660, 1130]);
          K.txt(svg, 490, 1100, "HASH", "lab-fg mid sm");
          var f = HE.print(svg, 820, 1130, "FIXED LENGTH");
          K.drawArrow(tl, go, C.hashing - 0.1, 0.4);
          K.pop(tl, f, C.fingerprint - 0.2);
          var nk = el("g", {}, svg);
          K.key(nk, 300, 1380, 0.9, true);
          K.cross(nk, 360, 1350, 18);
          K.txt(nk, 300, 1450, "NO KEY", "lab-fg mid sm");
          K.pop(tl, nk, C.key - 0.2);
          var nb = el("g", {}, svg);
          K.arrow(nb, [880, 1380], [600, 1380], "ln");
          K.cross(nb, 740, 1380, 20);
          K.txt(nb, 740, 1450, "NO WAY BACK", "lab-fg mid sm");
          K.pop(tl, nb, C.back - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
