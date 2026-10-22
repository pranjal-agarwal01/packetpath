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
          // A thousand orders at once: they wait in line, and the workers keep their own pace.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg), mv = el("g", {}, svg);
          QU.rail(top, 130, 650, 1250);
          QU.worker(top, 845, 1250);
          var XS = [600, 545, 490, 435, 380, 325, 270, 215];
          var ts = XS.map(function (x, k) {
            var t = QU.ticket(mv, x, 1250);
            tl.fromTo(t, { opacity: 0, y: -70 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, C.thousand - 0.15 + k * 0.09);
            return t;
          });
          // the worker takes one ticket at a time, at its own steady pace
          var step = 1.1;
          for (var k = 0; k < 3; k++) {
            var t0 = C.workers - 0.2 + k * step;
            QU.move(tl, ts[k], [55 * k, 0], [180, 0], t0, 0.45);
            QU.hide(tl, ts[k], t0 + 0.4, 0.12);
            for (var j = k + 1; j < ts.length; j++) QU.move(tl, ts[j], [55 * k, 0], [55 * (k + 1), 0], t0 + 0.45, 0.3);
          }
          var wait = G.pill(svg, 540, 1440, "THEY WAIT IN LINE", { align: "mid", size: 28 });
          QU.pop(tl, wait, C.line - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
