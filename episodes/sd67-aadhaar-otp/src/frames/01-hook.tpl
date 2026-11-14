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
          // Hook (and the cover): the app never checks your Aadhaar OTP. UIDAI checks it, in five steps.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var ph = K.phone(svg, 200, 1170, "YOUR OTP", 1.1);
          AO.otp(svg, 200, 1170, "••••••");
          var app = el("g", {}, svg);
          K.server(app, 520, 1130, 80, "THE APP");
          K.cross(app, 590, 1080, 20);
          var u = AO.uidai(svg, 830, 1170, "UIDAI");
          var ok = K.check(svg, 930, 1110, 22);
          var q = G.pill(svg, 540, 1430, "UIDAI CHECKS IT · 5 STEPS", { align: "mid", size: 28, h: 52 });
          K.punch(tl, app, C.never - 0.05, 1.05);
          K.punch(tl, u, C.uidai - 0.05, 1.06);
          K.punch(tl, q, C.five - 0.05, 1.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
