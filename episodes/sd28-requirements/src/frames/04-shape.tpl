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
          // Functional ones shape your APIs and data; non-functional ones shape the architecture.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.txt(svg, 300, 1060, "FUNCTIONAL", "lab-fg mid");
          K.txt(svg, 780, 1060, "NON-FUNCTIONAL", "lab-fg mid");
          var a1 = K.arrow(svg, [300, 1085], [300, 1135]), a2 = K.arrow(svg, [780, 1085], [780, 1135]);
          var api = el("g", {}, svg);
          K.card(api, 300, 1260, 380, 220, null, { lit: true });
          K.txt(api, 300, 1210, "APIs + DATA", "lab-fg mid");
          K.txt(api, 300, 1268, "POST /photos", "k-code mid");
          K.db(api, 300, 1308, 44, 40, null, false);
          var arch = el("g", {}, svg);
          K.card(arch, 780, 1260, 380, 220, null, { lit: true });
          K.txt(arch, 780, 1210, "ARCHITECTURE", "lab-fg mid");
          [690, 780, 870].forEach(function (x) { K.server(arch, x, 1300, 44, null); });
          K.drawArrow(tl, a1, C.apis - 0.35, 0.3);
          K.pop(tl, api, C.apis - 0.1);
          K.drawArrow(tl, a2, C.architecture - 0.35, 0.3);
          K.pop(tl, arch, C.architecture - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
