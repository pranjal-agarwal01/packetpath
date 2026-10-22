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
          // The origin answers; the edge keeps a copy, so the next person nearby gets it fast.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var r = QC.row(top, lines);
          QC.travel(tl, req, [QC.OX - 68, QC.Y], [[[QC.EX + 62, QC.Y], 0.45], [[QC.EX - 62, QC.Y], 0.12], [[QC.BX + 100, QC.Y], 0.45]], C.answers - 0.3);
          var copy = QC.doc(svg, QC.EX, 1176);
          QC.popIn(tl, copy, C.keeps - 0.1);
          tl.fromTo(r.e.hi, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.keeps - 0.05);
          var next = G.pill(svg, 540, 1070, "NEXT USER NEARBY: FAST", { align: "mid", size: 28 });
          QC.pop(tl, next, C.next - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
