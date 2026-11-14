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
          // Part two of our notification system. Providers fail, so a failed send is retried later, waiting longer each time.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          var w = K.server(top, 230, 1060, 96, "WORKER");
          var c = K.cloud(top, 830, 1080, "PROVIDER", 0.9);
          var ar = K.arrow(lines, [320, 1080], [710, 1080]);
          K.drawArrow(tl, ar, C.providers - 0.3, 0.4);
          K.popIn(tl, K.cross(svg, 520, 1080, 22), C.fail - 0.1);
          var axis = el("g", {}, svg);
          K.seg(axis, [180, 1330], [900, 1330], "ln-dim");
          K.pop(tl, axis, C.retried - 0.2);
          [[200, "TRY 1"], [330, "2"], [520, "3"], [880, "4"]].forEach(function (r, k) {
            var g = el("g", {}, svg);
            el("circle", { cx: r[0], cy: 1330, r: 12, class: "fg" }, g);
            K.txt(g, r[0], 1385, r[1], "lab-fg mid sm");
            K.pop(tl, g, C.later - 0.2 + k * 0.35);
          });
          K.reveal(tl, K.txt(svg, 540, 1460, "WAIT LONGER EACH TIME", "lab-fg mid"), C.longer - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
