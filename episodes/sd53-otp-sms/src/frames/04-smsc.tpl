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
          // The gateway hands it to your carrier's message center, usually over a protocol called SMPP.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var gw = K.card(svg, 210, 1180, 260, 100, "GATEWAY", { lit: true, size: 28 });
          var a = K.arrow(svg, [345, 1180], [600, 1180]);
          var sm = K.card(svg, 790, 1180, 340, 120, null, { lit: true });
          K.txt(sm, 790, 1170, "CARRIER'S", "lab mid sm");
          K.txt(sm, 790, 1210, "MESSAGE CENTER", "lab-fg mid");
          K.drawArrow(tl, a, C.hands - 0.1);
          K.pop(tl, sm, C.carrier - 0.2);
          var p = G.pill(svg, 472, 1130, "SMPP", { align: "mid", size: 28, h: 48 });
          K.popIn(tl, p, C.smpp - 0.15);
          K.pop(tl, K.txt(svg, 790, 1300, "(THE SMSC)", "lab mid sm"), C.center + 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
