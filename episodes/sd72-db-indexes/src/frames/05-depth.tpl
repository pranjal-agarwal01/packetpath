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
          // So even ten million rows are only a few levels deep.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var tr = IX.tree(svg, 540, 1010);
          tr.g.setAttribute("opacity", "0.45");
          var path = el("path", { d: "M540 1032L840 1128M840 1172L932 1268", class: "k-strike" }, svg);
          G.draw(tl, path, K.at(C.few - 0.2), 0.5);
          K.reveal(tl, K.txt(svg, 540, 1380, "10 MILLION ROWS", "lab-fg mid"), C.million - 0.1);
          K.popIn(tl, G.pill(svg, 540, 1460, "A FEW HOPS, NOT A FULL SCAN", { align: "mid", size: 26, h: 50 }), C.deep - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
