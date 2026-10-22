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
          // The edge has a copy: it answers from nearby, and the origin never hears about it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var r = QC.row(top, lines);
          var copy = QC.doc(svg, QC.EX, 1176);
          QC.popIn(tl, copy, C.copy - 0.15);
          tl.fromTo(r.e.hi, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.copy - 0.1);
          QC.travel(tl, req, [QC.EX - 62, QC.Y], [[[QC.BX + 100, QC.Y], 0.55]], C.answers - 0.1);
          var hit = G.pill(svg, 380, 1460, "HIT", { align: "mid", size: 28 });
          QC.pop(tl, hit, C.answers - 0.05);
          tl.fromTo(r.o, { opacity: 1 }, { opacity: 0.35, duration: 0.4, immediateRender: false }, C.server - 0.1);
          var never = G.pill(svg, QC.OX, 1176, "NEVER ASKED", { align: "mid", size: 24, outline: true });
          QC.pop(tl, never, C.never - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
