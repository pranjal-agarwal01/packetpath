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
          // How fast must it answer, and how much downtime is okay?
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var fast = el("g", {}, svg);
          el("rect", { x: 120, y: 1060, width: 390, height: 360, rx: 16, class: "card-fg" }, fast);
          el("circle", { cx: 315, cy: 1190, r: 66, class: "cq-ring" }, fast);
          el("rect", { x: 303, y: 1106, width: 24, height: 14, rx: 3, class: "cq-solid" }, fast);
          el("path", { d: "M315 1190L355 1150", class: "ln-fg" }, fast);
          el("circle", { cx: 315, cy: 1190, r: 6, class: "cq-solid" }, fast);
          el("text", { x: 315, y: 1325, class: "lab-fg mid" }, fast).textContent = "HOW FAST?";
          el("text", { x: 315, y: 1372, class: "cq-note mid" }, fast).textContent = "LATENCY";
          CQ.pop(tl, fast, C.fast - 0.15);
          var up = el("g", {}, svg), gap;
          el("rect", { x: 570, y: 1060, width: 390, height: 360, rx: 16, class: "card-fg" }, up);
          for (var k = 0; k < 10; k++) {
            var b = el("rect", { x: 612 + k * 31, y: 1150, width: 22, height: 80, rx: 4, class: k === 6 ? "cq-down" : "cq-solid" }, up);
            if (k === 6) gap = b;
          }
          el("text", { x: 765, y: 1325, class: "lab-fg mid" }, up).textContent = "DOWNTIME?";
          el("text", { x: 765, y: 1372, class: "cq-note mid" }, up).textContent = "AVAILABILITY";
          CQ.pop(tl, up, C.downtime - 0.15);
          CQ.pulse(tl, gap, C.okay - 0.05, 1.25);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
