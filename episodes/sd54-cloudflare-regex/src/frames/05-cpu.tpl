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
          // CPUs serving web traffic hit nearly a hundred percent everywhere, and visitors saw 502 errors.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.txt(svg, 540, 1040, "CPU, SERVING WEB TRAFFIC", "lab-fg mid");
          var ms = [0, 1, 2].map(function (k) { return K.meter(svg, 220, 1100 + k * 60, 640, 0.25); });
          ms.forEach(function (m, k) {
            tl.fromTo(m.fill, { attr: { d: "M220 " + (1100 + k * 60) + "H380" } }, { attr: { d: "M220 " + (1100 + k * 60) + "H850" }, duration: 0.8, ease: "power2.in", immediateRender: false }, K.at(C.hundred - 0.5 + k * 0.1));
          });
          K.reveal(tl, K.txt(svg, 860, 1300, "≈ 100%", "lab-fg end"), C.percent - 0.1);
          var e = el("g", {}, svg);
          K.browser(e, 540, 1400, 340, 130, null);
          K.txt(e, 540, 1430, "502", "k-num");
          K.pop(tl, e, C.r502 - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
