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
          // Many NoSQL databases spread data across lots of machines.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg), req = el("g", {}, svg);
          var xs = [250, 430, 610, 790];
          xs.forEach(function (x, i) {
            SQ.box(top, x, 1360, 80);
            el("text", { x: x, y: 1418, class: "lab mid" }, top).textContent = "NODE " + (i + 1);
          });
          // a stack of documents at the top, dealt out to the machines
          var stack = [];
          for (var k = 0; k < 8; k++) {
            var d = el("g", {}, svg);
            el("rect", { x: 500, y: 1050, width: 80, height: 96, rx: 8, class: "card-fg" }, d);
            el("path", { d: "M514 1080H566M514 1100H556M514 1120H562", class: "txtl" }, d);
            stack.push(d);
          }
          stack.forEach(function (d, k) {
            var x = xs[k % 4] - 540, t = C.spread - 0.2 + k * 0.16;
            tl.fromTo(d, { x: 0, y: 0, scale: 1, transformOrigin: "50% 50%" },
              { x: x, y: 230, scale: 0.45, duration: 0.5, ease: "power2.inOut", immediateRender: false }, t);
            tl.fromTo(d, { opacity: 1 }, { opacity: 0, duration: 0.15, immediateRender: false }, t + 0.45);
          });
          var out = G.pill(svg, 540, 1462, "SCALE OUT · MANY MACHINES", { align: "mid", size: 28 });
          SQ.pop(tl, out, C.machines - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
