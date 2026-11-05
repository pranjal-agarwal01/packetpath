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
          // The index needed a full restart, not done at that size in years. It took hours.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.txt(svg, 540, 1070, "FULL RESTART", "lab-fg mid");
          var m = K.meter(svg, 200, 1150, 680, 0.02);
          tl.fromTo(m.fill, { attr: { d: "M200 1150H214" } }, { attr: { d: "M200 1150H880" }, duration: 3.2, ease: "none", immediateRender: false }, K.at(C.restart));
          K.pop(tl, G.pill(svg, 540, 1270, "NOT DONE AT THIS SIZE IN YEARS", { align: "mid", size: 26, h: 46, outline: true }), C.years - 0.2);
          K.popIn(tl, G.pill(svg, 540, 1400, "IT TOOK HOURS", { align: "mid", size: 32, h: 58 }), C.hours - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
