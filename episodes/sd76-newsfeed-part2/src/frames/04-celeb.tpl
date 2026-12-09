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
          // But a celebrity post means millions of writes at once.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var pc = NF.post(svg, 540, 1060, "", true);
          K.txt(pc, 540, 1180, "CELEBRITY POST", "lab-fg mid");
          K.pop(tl, pc, C.celebrity - 0.25);
          var grid = el("g", {}, svg), cells = [];
          for (var r = 0; r < 3; r++) for (var c = 0; c < 12; c++) {
            cells.push(el("rect", { x: 180 + c * 62, y: 1230 + r * 52, width: 44, height: 36, rx: 6, class: "card-fg" }, grid));
          }
          tl.fromTo(cells, { opacity: 0 }, { opacity: 1, duration: 0.15, stagger: 0.02, ease: "none" }, K.at(C.millions - 0.15));
          K.popIn(tl, G.pill(svg, 540, 1430, "MILLIONS OF WRITES", { align: "mid", size: 30, h: 54 }), C.writes - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
