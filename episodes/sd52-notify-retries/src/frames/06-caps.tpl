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
          // And it caps messages per user, bundling a burst of events into one digest instead of fifty pings.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var dots = el("g", {}, svg);
          for (var i = 0; i < 18; i++) el("circle", { cx: 170 + (i % 6) * 46, cy: 1080 + Math.floor(i / 6) * 50, r: 12, class: "dotf" }, dots);
          K.pop(tl, dots, C.burst - 0.15);
          K.txt(svg, 285, 1270, "MANY EVENTS", "lab mid sm");
          var ar = K.arrow(svg, [460, 1130], [620, 1130]);
          K.drawArrow(tl, ar, C.digest - 0.35, 0.35);
          var env = el("g", {}, svg);
          K.envelope(env, 780, 1130, 200, true);
          K.txt(env, 780, 1270, "ONE DIGEST", "lab-fg mid sm");
          K.pop(tl, env, C.digest - 0.1);
          K.pop(tl, G.pill(svg, 540, 1400, "A CAP PER USER", { align: "mid", size: 28, h: 50, outline: true }), C.caps - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
