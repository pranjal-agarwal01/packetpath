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
          // It sends the text to an SMS gateway, a company that connects apps to phone networks.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var srv = K.server(svg, 180, 1160, 90, "SERVER");
          var a = K.arrow(svg, [270, 1180], [410, 1180]);
          var gw = K.card(svg, 590, 1180, 300, 110, "SMS GATEWAY", { lit: true, size: 30 });
          K.drawArrow(tl, a, C.sends - 0.1);
          K.pop(tl, gw, C.gateway - 0.2);
          var nets = el("g", {}, svg);
          [1090, 1180, 1270].forEach(function (y) { K.arrow(nets, [745, 1180], [820, y], "ln"); });
          K.txt(nets, 840, 1190, "NETWORKS", "lab-fg sm");
          K.pop(tl, nets, C.networks - 0.2);
          K.pop(tl, G.pill(svg, 590, 1400, "A COMPANY YOU NEVER SEE", { align: "mid", size: 26, h: 46, outline: true }), C.company - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
