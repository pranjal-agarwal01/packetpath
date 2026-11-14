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
          // Hook (and the cover): don't poll your server every second; open one line and let it talk.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var e = WS.ends(svg, 1200);
          var polls = el("g", {}, svg);
          [1060, 1110, 1160].forEach(function (y) { K.arrow(polls, [320, y], [780, y], "ln"); });
          K.txt(polls, 550, 1045, "ANYTHING NEW? × 3", "lab mid sm");
          var p = WS.pipe(svg, 1330);
          K.txt(svg, 550, 1400, "ONE OPEN LINE", "lab-fg mid");
          K.cross(svg, 550, 1205, 20);
          K.punch(tl, polls, C.poll - 0.05, 1.04);
          K.punch(tl, p, C.line - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
