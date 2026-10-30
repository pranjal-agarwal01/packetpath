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
          // Hook (and the cover): the empty first box, five numbered questions, ask them first.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var box = el("g", {}, svg);
          el("rect", { x: 380, y: 1010, width: 320, height: 170, rx: 16, class: "cq-slot" }, box);
          el("text", { x: 540, y: 1118, class: "cq-qm" }, box).textContent = "?";
          el("text", { x: 540, y: 1228, class: "cq-note mid" }, box).textContent = "YOUR FIRST BOX: NOT YET";
          var nums = el("g", {}, svg), dots = [];
          [1, 2, 3, 4, 5].forEach(function (n, i) {
            var g = el("g", {}, nums), x = 300 + i * 120;
            el("circle", { cx: x, cy: 1318, r: 32, class: "cq-n-c" }, g);
            el("text", { x: x, y: 1329, class: "cq-n-t" }, g).textContent = n;
            dots.push(g);
          });
          var ask = G.pill(svg, 540, 1430, "ASK THESE FIRST", { align: "mid", size: 30, h: 54 });
          CQ.pulse(tl, box, C.draw - 0.05, 1.05);
          dots.forEach(function (d, i) { CQ.pulse(tl, d, C.five - 0.05 + i * 0.08, 1.18); });
          CQ.pulse(tl, ask, C.questions - 0.05, 1.08);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
