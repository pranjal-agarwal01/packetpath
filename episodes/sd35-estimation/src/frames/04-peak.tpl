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
          // Traffic isn't flat, so plan for double at peak: four hundred a second.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var g = el("g", {}, svg);
          // a day of traffic: the curve tops out (flat tangent) at (740, 1160), twice as high above 1400 as the average
          var d = "M140 1330C220 1330 260 1300 330 1290S440 1320 520 1280S660 1160 740 1160S860 1290 940 1300";
          var wave = el("path", { d: d, class: "ln-fg" }, g);
          G.draw(tl, wave, K.at(C.traffic - 0.1), 0.8);
          var avg = el("path", { d: "M140 1280H940", class: "dash" }, svg);
          K.reveal(tl, avg, C.flat - 0.1);
          K.reveal(tl, K.txt(svg, 150, 1262, "AVERAGE 200/s", "lab sm"), C.flat);
          var pk = el("g", {}, svg);
          el("path", { d: "M600 1160H900", class: "dash" }, pk);
          el("circle", { cx: 740, cy: 1160, r: 10, class: "fg" }, pk);
          K.txt(pk, 740, 1125, "PEAK ≈ 2× AVERAGE", "lab-fg mid");
          K.pop(tl, pk, C.peak - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1450, "PLAN FOR 400 / s", { align: "mid", size: 30, h: 54 }), C.four - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
