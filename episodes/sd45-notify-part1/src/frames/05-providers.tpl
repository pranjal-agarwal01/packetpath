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
          // Each worker calls its provider: Apple or Google for push, an SMS gateway, an email service.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var ws = el("g", {}, svg);
          [1070, 1230, 1390].forEach(function (y) { K.server(ws, 200, y - 30, 50); });
          var pv = [["APPLE / GOOGLE PUSH", 1070, "apple"], ["SMS GATEWAY", 1230, "gateway"], ["EMAIL SERVICE", 1390, "email"]];
          pv.forEach(function (r) {
            var g = el("g", {}, svg);
            K.arrow(g, [270, r[1]], [440, r[1]]);
            K.card(g, 660, r[1], 400, 84, r[0], { lit: true, size: 26 });
            K.pop(tl, g, C[r[2]] - 0.2);
          });
          var ph = K.phone(svg, 960, 1230, null, 0.8);
          K.pop(tl, ph, C.email + 0.3);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
