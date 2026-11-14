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
          // Hook (and the cover): your OTP never comes straight from the app; two other companies touch it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var app = K.card(svg, 170, 1200, 190, 110, "APP", { lit: true, size: 30 });
          var mid = el("g", {}, svg);
          [["?", 430], ["?", 650]].forEach(function (r) {
            K.card(mid, r[1], 1200, 150, 110, null, { dash: true });
            K.qmark(mid, r[1], 1200, 30);
          });
          var ph = OT.phoneCode(svg, 900, 1200, "482 913");
          var ar = el("g", {}, svg);
          K.arrow(ar, [270, 1200], [350, 1200]);
          K.arrow(ar, [510, 1200], [570, 1200]);
          K.arrow(ar, [730, 1200], [800, 1200]);
          K.txt(svg, 540, 1420, "TWO COMPANIES IN THE MIDDLE", "lab-fg mid");
          K.punch(tl, mid, C.two - 0.05, 1.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
