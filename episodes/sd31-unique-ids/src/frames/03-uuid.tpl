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
          // Random UUIDs need no coordination, but they're long, and they don't sort by time.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.sheet(svg, 140, 1030, 800, [{ t: "f47ac10b-58cc-4372-a567-0e02b2c3d479" }]);
          K.txt(svg, 540, 1180, "RANDOM UUID · 128 BITS", "lab mid");
          K.pop(tl, SF.verdict(svg, 1270, "NO COORDINATION", true), C.coordination - 0.15);
          K.pop(tl, SF.verdict(svg, 1350, "LONG: 36 CHARACTERS", false), C.long - 0.15);
          K.pop(tl, SF.verdict(svg, 1430, "NO TIME ORDER", false), C.time - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
