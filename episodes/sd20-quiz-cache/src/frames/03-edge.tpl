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
          // Expired? The request goes out to the CDN edge closest to you.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          QC.seg(lines, [QC.BX + 100, QC.Y], [QC.EX + 98, QC.Y], "ln");
          QC.browser(top, QC.BX, QC.Y, "BROWSER");
          var e = QC.server(top, QC.EX + 160, QC.Y, 96, "CDN EDGE");
          var exp = G.pill(svg, QC.BX, 1150, "EXPIRED", { align: "mid", size: 28, outline: true });
          QC.pop(tl, exp, C.expired - 0.1);
          QC.travel(tl, req, [QC.BX + 100, QC.Y], [[[QC.EX + 98, QC.Y], 0.6]], C.goes - 0.2);
          tl.fromTo(e.hi, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.edge - 0.1);
          var near = G.pill(svg, QC.EX + 160, 1150, "CLOSEST TO YOU", { align: "mid", size: 26 });
          QC.pop(tl, near, C.closest - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
