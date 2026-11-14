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
          // Before sending, it checks the user's preferences: which channels they allow, and their quiet hours.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var s = K.card(svg, 540, 1210, 560, 360, null, { lit: true });
          K.txt(svg, 540, 1080, "PREFERENCES", "lab-fg mid");
          K.pop(tl, s, C.preferences - 0.2);
          [["PUSH", true], ["SMS", false], ["EMAIL", true]].forEach(function (r, k) {
            var g = el("g", {}, svg), y = 1150 + k * 66;
            K.txt(g, 330, y + 10, r[0], "lab-fg");
            if (r[1]) K.check(g, 730, y, 20); else K.cross(g, 730, y, 20);
            K.pop(tl, g, C.channels - 0.1 + k * 0.2);
          });
          var qh = el("g", {}, svg);
          K.seg(qh, [300, 1335], [780, 1335], "ln-dim");
          K.txt(qh, 540, 1350 + 18, "QUIET 22:00 – 07:00", "lab-fg mid sm");
          K.pop(tl, qh, C.quiet - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
