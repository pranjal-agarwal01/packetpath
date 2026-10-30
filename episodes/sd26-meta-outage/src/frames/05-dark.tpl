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
          // Nobody can look up Facebook's addresses; the servers keep running, just unreachable.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          MO.bubble(svg, 110, 1100, "facebook.com → ?", 30);
          MO.phone(svg, 200, 1298);
          el("path", { d: "M540 1056V1478", class: "wall" }, svg);
          var srv = el("text", { x: 815, y: 1140, class: "lab mid" }, svg);
          srv.textContent = "SERVERS";
          var r = MO.rack(svg, 705, 1170);
          var no = G.pill(svg, 200, 1438, "NO ANSWER", { align: "mid", size: 26, h: 44, outline: true });
          MO.pop(tl, no, C.nobody - 0.1);
          var run = el("text", { x: 815, y: 1424, class: "lab-fg mid" }, svg);
          run.textContent = "RUNNING";
          MO.pop(tl, run, C.running - 0.12);
          MO.punch(tl, r, C.running - 0.05, 1.04);
          var un = G.pill(svg, 540, 1275, "UNREACHABLE", { align: "mid", size: 28 });
          MO.popIn(tl, un, C.just - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
