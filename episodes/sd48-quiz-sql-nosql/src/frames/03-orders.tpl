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
          // Two: an online store's orders, joining customers, products and payments. Usually SQL.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg);
          var o = QS.table(svg, 540, 1180, "ORDERS");
          K.pop(tl, o, C.orders - 0.15);
          [[C.customers, 210, 1060, "CUSTOMERS"], [C.products, 870, 1060, "PRODUCTS"], [C.payments, 870, 1300, "PAYMENTS"]].forEach(function (r) {
            var t = QS.table(svg, r[1], r[2], r[3]);
            var l = K.seg(lines, [r[1] < 540 ? r[1] + 110 : r[1] - 110, r[2]], [r[1] < 540 ? 430 : 650, 1180], "ln-fg");
            K.pop(tl, t, r[0] - 0.12);
            G.draw(tl, l, K.at(r[0]), 0.3);
          });
          K.reveal(tl, K.txt(svg, 230, 1290, "JOINED BY IDS", "lab mid sm"), C.relations - 0.1);
          K.popIn(tl, QS.answer(svg, "USUALLY SQL"), C.usually - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
