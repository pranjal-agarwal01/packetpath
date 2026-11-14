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
          // Your laptop sends a request. The router swaps in its public address and a port, and notes it in a table.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lp = K.laptop(svg, 180, 1080, "LAPTOP", 0.6);
          var r = NT.router(svg, 540, 1080, "ROUTER");
          var c = K.cloud(svg, 900, 1070, null, 0.6);
          var a1 = K.arrow(svg, [270, 1080], [450, 1080]);
          var a2 = K.arrow(svg, [630, 1080], [810, 1080]);
          K.drawArrow(tl, a1, C.sends - 0.1, 0.35);
          var from1 = K.txt(svg, 360, 1050, "192.168.1.8", "lab mid sm");
          K.reveal(tl, from1, C.request - 0.2);
          K.drawArrow(tl, a2, C.swaps - 0.1, 0.35);
          var from2 = K.txt(svg, 720, 1050, "203.0.113.7", "lab-fg mid sm");
          K.reveal(tl, from2, C.public - 0.15);
          var t = K.sheet(svg, 220, 1240, 640, [{ t: "PUBLIC PORT → DEVICE", c: "lab-fg" }, { t: "40001 → 192.168.1.8", c: "k-code" }], { lh: 54 });
          K.pop(tl, t, C.table - 0.25);
          K.txt(svg, 930, 1478, "SIMPLIFIED", "lab end sm");

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
