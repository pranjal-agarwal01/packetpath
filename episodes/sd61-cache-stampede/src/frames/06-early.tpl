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
          // Fix two: refresh hot keys just before they expire, and add a little random jitter to expiry times.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.txt(svg, 150, 1060, "TIME →", "lab sm");
          var bar = el("g", {}, svg);
          el("path", { d: "M150 1130H930", class: "bar-t" }, bar);
          el("path", { d: "M900 1100V1160", class: "ln-fg" }, bar);
          K.txt(bar, 900, 1200, "EXPIRY", "lab mid sm");
          var r = el("g", {}, svg);
          el("path", { d: "M780 1100V1160", class: "ln-fg" }, r);
          G.pill(r, 780, 1080, "REFRESH", { align: "mid", size: 22, h: 40 });
          K.pop(tl, r, C.refresh - 0.15);
          var jit = el("g", {}, svg);
          [["key A", 820], ["key B", 690], ["key C", 905], ["key D", 760]].forEach(function (k, i) {
            var y = 1290 + i * 52;
            K.txt(jit, 150, y + 10, k[0], "k-code-d");
            el("path", { d: "M300 " + y + "H" + k[1], class: "bar-f" }, jit);
          });
          K.pop(tl, jit, C.jitter - 0.2);
          K.pop(tl, K.txt(svg, 940, 1520, "EXPIRIES SPREAD OUT", "lab-fg end sm"), C.times - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
