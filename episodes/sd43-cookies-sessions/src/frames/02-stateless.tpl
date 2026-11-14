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
          // HTTP is stateless. Each request arrives alone, with no memory of the last one.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), mv = el("g", {}, svg);
          K.seg(lines, [300, 1180], [760, 1180], "ln");
          K.laptop(svg, 200, 1170, "YOU", 0.8);
          var srv = K.server(svg, 870, 1150, 90, "SERVER");
          K.pop(tl, G.pill(svg, 540, 1050, "HTTP IS STATELESS", { align: "mid", size: 30, h: 54 }), C.stateless - 0.15);
          [C.each, C.request, C.alone].forEach(function (t) { K.travel(tl, K.packet(mv), [310, 1150], [760, 1150], t - 0.1, 0.55); });
          K.pop(tl, G.pill(svg, 540, 1420, "NO MEMORY OF THE LAST ONE", { align: "mid", size: 26, h: 46, outline: true }), C.memory - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
