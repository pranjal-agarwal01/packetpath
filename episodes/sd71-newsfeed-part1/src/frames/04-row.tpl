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
          // The post service saves one small row: ID, author, caption, time.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var d = K.db(svg, 540, 990, 90, 70);
          K.pop(tl, d, C.saves - 0.2);
          var t = el("g", {}, svg);
          var cols = [["ID", 230], ["AUTHOR", 410], ["CAPTION", 630], ["TIME", 850]];
          el("rect", { x: 140, y: 1150, width: 800, height: 160, rx: 14, class: "card-fg" }, t);
          el("path", { d: "M140 1225H940", class: "ln" }, t);
          cols.forEach(function (c) { K.txt(t, c[1], 1200, c[0], "lab mid sm"); });
          var r = el("g", {}, svg);
          [["1873", 230], ["you", 410], ["sunset", 630], ["10:02", 850]].forEach(function (c) { K.txt(r, c[1], 1283, c[0], "k-code mid"); });
          K.pop(tl, t, C.row - 0.2);
          K.reveal(tl, r, C.id - 0.1);
          K.popIn(tl, G.pill(svg, 540, 1430, "ONE SMALL ROW", { align: "mid", size: 28, h: 52 }), C.time - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
