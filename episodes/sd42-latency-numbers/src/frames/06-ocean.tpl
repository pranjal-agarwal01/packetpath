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
          // And a packet from California to Europe and back takes about a hundred and fifty milliseconds.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var g = el("g", {}, svg);
          el("circle", { cx: 220, cy: 1130, r: 12, class: "fg" }, g);
          el("circle", { cx: 860, cy: 1130, r: 12, class: "fg" }, g);
          K.txt(g, 220, 1180, "CALIFORNIA", "lab-fg mid sm");
          K.txt(g, 860, 1180, "EUROPE", "lab-fg mid sm");
          var waves = el("path", { d: "M420 1150q20 -14 40 0t40 0t40 0t40 0t40 0t40 0", class: "ln" }, g);
          var arc = el("path", { d: "M220 1110Q540 900 860 1110", class: "ln-fg" }, svg);
          var arc2 = el("path", { d: "M860 1110Q540 1000 220 1110", class: "dash" }, svg);
          K.pop(tl, g, C.california - 0.25);
          G.draw(tl, arc, K.at(C.europe - 0.2), 0.5);
          G.draw(tl, arc2, K.at(C.back - 0.1), 0.5);
          var n = K.txt(svg, 540, 1290, "≈ 150 ms", "k-num");
          K.popIn(tl, n, C.fifty - 0.12);
          var ru = LT.ruler(svg, 1380);
          [100, 1e5, 5e5, 1e7].forEach(function (v) { ru.mark(v, "lt-mark-d"); });
          var m = ru.mark(1.5e8);
          K.pop(tl, m, C.milliseconds - 0.15);
          K.txt(svg, 930, 1478, "APPROXIMATE", "lab end sm");
          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
