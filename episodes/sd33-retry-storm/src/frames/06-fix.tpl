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
          // The fix: back off, wait longer each time, add random jitter, and cap retries at one layer.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.seg(svg, [140, 1160], [940, 1160], "ln");
          K.txt(svg, 140, 1120, "TIME →", "lab sm");
          var gaps = [160, 260, 460, 860];
          // the dots jitter; their labels stay put
          var dots = gaps.map(function (x, k) {
            var g = el("g", {}, svg);
            el("circle", { cx: x, cy: 1160, r: 12, class: "fg" }, g);
            K.pop(tl, K.txt(svg, x, 1215, "TRY " + (k + 1), "lab mid sm"), C.longer - 0.3 + k * 0.12);
            return g;
          });
          var back = G.pill(svg, 540, 1060, "WAIT 1s, THEN 2s, THEN 4s", { align: "mid", size: 26, h: 46, outline: true });
          K.pop(tl, back, C.back - 0.15);
          dots.forEach(function (d, k) { K.pop(tl, d, C.longer - 0.3 + k * 0.12); });
          dots.forEach(function (d, k) {
            tl.fromTo(d, { x: 0 }, { x: [14, -18, 22, -12][k], duration: 0.35, ease: "power2.out", immediateRender: false }, K.at(C.jitter - 0.05 + k * 0.05));
          });
          K.pop(tl, K.txt(svg, 540, 1300, "+ RANDOM JITTER: CLIENTS DON'T SYNC UP", "lab-fg mid sm"), C.jitter - 0.1);
          K.pop(tl, G.pill(svg, 540, 1420, "RETRY AT ONE LAYER ONLY", { align: "mid", size: 30, h: 54 }), C.cap - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
