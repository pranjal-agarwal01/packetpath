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
          // The reply comes back to that port, and the router passes it to your laptop.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var c = K.cloud(svg, 900, 1070, null, 0.6);
          var r = NT.router(svg, 540, 1080, "ROUTER");
          var lp = K.laptop(svg, 180, 1080, "LAPTOP", 0.6);
          var a1 = K.arrow(svg, [810, 1080], [630, 1080]);
          var a2 = K.arrow(svg, [450, 1080], [270, 1080]);
          K.drawArrow(tl, a1, C.reply - 0.1, 0.4);
          K.reveal(tl, K.txt(svg, 720, 1050, "TO PORT 40001", "lab-fg mid sm"), C.port - 0.2);
          var t = K.sheet(svg, 220, 1240, 640, [{ t: "PUBLIC PORT → DEVICE", c: "lab-fg" }, { t: "40001 → 192.168.1.8", c: "k-code" }], { lh: 54 });
          var hit = el("rect", { x: 236, y: 1316, width: 608, height: 52, rx: 8, class: "nt-hit" }, svg);
          K.reveal(tl, hit, C.router - 0.1);
          K.drawArrow(tl, a2, C.passes - 0.1, 0.4);
          K.punch(tl, lp, C.laptop - 0.05, 1.08);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
