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
          // Three: you type it into the app. Only one OTP is valid at a time, and it expires.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var app = K.browser(svg, 360, 1130, 420, 190, null);
          K.txt(svg, 360, 1110, "ENTER OTP", "lab-fg mid sm");
          var d = AO.otp(svg, 360, 1170, "482917");
          K.reveal(tl, d, C.type - 0.1, 0.5);
          K.pop(tl, G.pill(svg, 360, 1330, "ONLY ONE VALID AT A TIME", { align: "mid", size: 24, h: 44, outline: true }), C.only - 0.15);
          var clk = el("g", {}, svg);
          el("circle", { cx: 800, cy: 1150, r: 70, class: "card-fg" }, clk);
          el("path", { d: "M800 1150V1100M800 1150L835 1170", class: "ln-fg" }, clk);
          K.pop(tl, clk, C.expires - 0.2);
          K.pop(tl, K.txt(svg, 800, 1270, "IT EXPIRES", "lab-fg mid"), C.expires - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
