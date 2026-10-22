<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .kv-h { fill: #161616; }
        .kv-g { stroke: #3c3c3a; stroke-width: 2; fill: none; }
        .row-hi { fill: none; stroke: #f2f2f0; stroke-width: 2.6; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg></div>
      </div>
      <script>
        /*__LIB__*/
        /*__SCENE__*/
        /*__CUES__*/
        (function () {
          // Store code -> long link as one row in a key-value store.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg);
          var X = 150, W1 = 270, W2 = 510, Y = 1120, H = 76;
          var tbl = el("g", {}, top);
          el("rect", { x: X, y: Y, width: W1 + W2, height: H * 2, rx: 10, class: "card" }, tbl);
          el("rect", { x: X + 1.2, y: Y + 1.2, width: W1 + W2 - 2.4, height: H - 1.2, rx: 9, class: "kv-h" }, tbl);
          el("path", { d: "M" + X + " " + (Y + H) + "H" + (X + W1 + W2) + "M" + (X + W1) + " " + Y + "V" + (Y + 2 * H), class: "kv-g" }, tbl);
          US.txt(tbl, X + 22, Y + 48, "KEY", "lab");
          US.txt(tbl, X + W1 + 22, Y + 48, "VALUE", "lab");
          var k = US.txt(top, X + 22, Y + H + 50, US.CODE, "mono-fg", { size: 34 });
          var v = US.txt(top, X + W1 + 22, Y + H + 48, US.LONG_S, "mono", { size: 28 });
          var hi = el("rect", { x: X + 4, y: Y + H + 4, width: W1 + W2 - 8, height: H - 8, rx: 7, class: "row-hi" }, top);
          var pill = G.pill(svg, 540, 1420, "KEY-VALUE STORE", { align: "mid", size: 28 });
          US.pop(tl, tbl, C.save - 0.25);
          US.pop(tl, k, C.code - 0.1);
          US.pop(tl, v, C.long - 0.1);
          tl.fromTo(hi, { opacity: 0 }, { opacity: 1, duration: 0.25 }, C.row - 0.05);
          US.pop(tl, pill, C.store - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
