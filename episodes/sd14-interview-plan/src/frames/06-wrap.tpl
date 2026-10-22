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
          // Minutes 40-45: bottlenecks, trade-offs and what you'd build next.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var b = IP.bar(svg, 1080, 4);
          IP.fill(tl, b, C.last - 0.15);
          var items = [["BOTTLENECKS", C.bottlenecks], ["TRADE-OFFS", C.tradeoffs], ["WHAT YOU'D BUILD NEXT", C.next]];
          items.forEach(function (it, i) {
            var p = G.pill(svg, 540, 1255 + i * 90, it[0], { align: "mid", size: 32, h: 58, outline: i > 0 });
            IP.pop(tl, p, it[1] - 0.1);
          });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
