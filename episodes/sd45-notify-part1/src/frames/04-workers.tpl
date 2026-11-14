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
          // Each channel gets its own queue and its own workers: push, SMS, email.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var qs = [["PUSH", 1080], ["SMS", 1230], ["EMAIL", 1380]].map(function (r) { return NT.tube(svg, 300, 700, r[1], 4, r[0]); });
          var ws = el("g", {}, svg);
          [1080, 1230, 1380].forEach(function (y) {
            K.arrow(ws, [710, y], [780, y]);
            K.server(ws, 850, y - 34, 56);
          });
          K.txt(ws, 850, 1490, "WORKERS", "lab-fg mid sm");
          K.pop(tl, qs[0], C.queue - 0.2);
          K.pop(tl, qs[1], C.queue);
          K.pop(tl, qs[2], C.queue + 0.2);
          K.pop(tl, ws, C.workers - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
