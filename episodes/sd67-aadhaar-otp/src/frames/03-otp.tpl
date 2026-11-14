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
          // Two: UIDAI makes a one-time password and sends it to your registered mobile or email.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var u = AO.uidai(svg, 270, 1120);
          K.pop(tl, G.pill(svg, 270, 1240, "ONE-TIME PASSWORD", { align: "mid", size: 24, h: 44, outline: true }), C.password - 0.15);
          var a = K.arrow(svg, [400, 1150], [690, 1150]);
          K.drawArrow(tl, a, C.sends - 0.1, 0.4);
          var ph = el("g", {}, svg);
          K.phone(ph, 790, 1180, null, 1.2);
          AO.otp(ph, 790, 1170, "482917");
          K.pop(tl, ph, C.registered - 0.2);
          K.pop(tl, K.txt(svg, 790, 1330, "REGISTERED MOBILE", "lab-fg mid sm"), C.mobile - 0.1);
          K.pop(tl, K.envelope(svg, 790, 1410, 70, true), C.email - 0.1);
          K.pop(tl, K.txt(svg, 540, 1460, "EXAMPLE CODE", "lab mid sm"), C.registered);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
