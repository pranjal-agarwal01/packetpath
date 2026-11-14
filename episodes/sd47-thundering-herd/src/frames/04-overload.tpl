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
          // The server can't handle them all at once. Requests time out, and it falls over again.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var srv = K.server(svg, 300, 1150, 110, null);
          K.txt(svg, 690, 1060, "LOAD", "lab-fg mid");
          var m = K.meter(svg, 500, 1110, 380, 0.3);
          tl.fromTo(m.fill, { attr: { d: "M500 1110H614" } }, { attr: { d: "M500 1110H880" }, duration: 0.8, ease: "power2.in", immediateRender: false }, K.at(C.handle - 0.2));
          var to = el("g", {}, svg);
          [[620, 1210], [770, 1280]].forEach(function (p) { G.pill(to, p[0], p[1], "TIMEOUT", { align: "mid", size: 24, h: 44, outline: true }); });
          K.pop(tl, to, C.time - 0.15);
          var x = K.cross(svg, 380, 1080, 26);
          K.popIn(tl, x, C.falls - 0.1);
          K.pop(tl, G.pill(svg, 540, 1430, "DOWN AGAIN", { align: "mid", size: 30, h: 54 }), C.again - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
