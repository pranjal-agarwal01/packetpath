<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .colh { font: 600 44px "Geist Mono", monospace; fill: #f2f2f0; text-anchor: middle; }
        .item { font: 500 27px "Geist", sans-serif; fill: #c9c9c7; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg></div>
      </div>
      <script>
        /*__LIB__*/
        /*__SCENE__*/
        /*__CUES__*/
        (function () {
          // The rule of thumb: money and orders -> SQL; huge scale, changing shape -> NoSQL.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          function col(x, title, items) {
            var g = el("g", {}, svg);
            el("rect", { x: x, y: 1040, width: 360, height: 330, rx: 12, class: "card" }, g);
            el("text", { x: x + 180, y: 1105, class: "colh" }, g).textContent = title;
            var its = items.map(function (t, i) {
              var e = el("text", { x: x + 30, y: 1180 + i * 56, class: "item" }, g);
              e.textContent = "• " + t;
              return e;
            });
            return { g: g, its: its };
          }
          var L = col(130, "SQL", ["money, payments", "orders", "rows must add up"]);
          var R = col(580, "NoSQL", ["huge scale", "changing shape", "many machines"]);
          [L, R].forEach(function (c) { c.its.forEach(function (e) { e.setAttribute("opacity", 0.25); }); });
          [[L.its[0], C.money], [L.its[1], C.orders], [L.its[2], C.add], [R.its[0], C.huge], [R.its[1], C.changing], [R.its[2], C.changing + 0.4]]
            .forEach(function (p) { tl.fromTo(p[0], { opacity: 0.25 }, { opacity: 1, duration: 0.25, immediateRender: false }, p[1] - 0.1); });
          var a = G.pill(svg, 310, 1430, "PICK SQL", { align: "mid", size: 28 });
          var b = G.pill(svg, 760, 1430, "PICK NoSQL", { align: "mid", size: 28 });
          SQ.pop(tl, a, C.sql - 0.05);
          SQ.pop(tl, b, C.nosql - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
