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
          // The ID sorts by time, so newest first is cheap.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var bar = el("g", {}, svg);
          el("rect", { x: 160, y: 990, width: 760, height: 80, rx: 12, class: "card-fg" }, bar);
          el("rect", { x: 160, y: 990, width: 400, height: 80, rx: 12, class: "pill" }, bar);
          K.txt(bar, 360, 1041, "TIME", "pill-t mid");
          el("path", { d: "M740 990V1070", class: "ln" }, bar);
          K.txt(bar, 650, 1041, "MACHINE", "lab mid sm");
          K.txt(bar, 830, 1041, "COUNT", "lab mid sm");
          K.txt(bar, 540, 1120, "THE POST ID", "lab-fg mid sm");
          K.pop(tl, bar, C.id - 0.15);
          var ls = el("g", {}, svg);
          [["1875  newest", "k-code"], ["1874", "k-code-d"], ["1873", "k-code-d"]].forEach(function (r, i) {
            K.txt(ls, 300, 1220 + i * 56, r[0], r[1]);
          });
          K.arrow(ls, [250, 1190], [250, 1320], "ln");
          K.pop(tl, ls, C.newest - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1450, "SORTED BY ID = BY TIME", { align: "mid", size: 26, h: 50, outline: true }), C.cheap - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
