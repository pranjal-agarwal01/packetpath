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
          // Only on a miss does the request travel all the way to the origin server.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var r = QC.row(top, lines);
          var only = G.pill(svg, 540, 1070, "ONLY ON A MISS", { align: "mid", size: 30, h: 54 });
          QC.pop(tl, only, C.only - 0.1);
          var miss = G.pill(svg, QC.EX, 1176, "MISS", { align: "mid", size: 26, outline: true });
          QC.pop(tl, miss, C.miss - 0.1);
          QC.travel(tl, req, [QC.BX + 100, QC.Y], [[[QC.EX - 62, QC.Y], 0.45], [[QC.EX + 62, QC.Y], 0.12], [[QC.OX - 68, QC.Y], 0.5]], C.travel - 0.25);
          tl.fromTo(r.o.hi, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.origin - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
