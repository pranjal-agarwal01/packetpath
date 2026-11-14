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
          // Hook (and the cover): don't let a retry send the same alert twice.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var ph = el("g", {}, svg);
          el("rect", { x: 330, y: 990, width: 420, height: 400, rx: 36, class: "card" }, ph);
          var a = NT.note(svg, 540, 1110, "ORDER SHIPPED");
          var b = NT.note(svg, 540, 1200, "ORDER SHIPPED");
          K.cross(svg, 745, 1200, 22);
          var p = G.pill(svg, 540, 1330, "SAME ALERT, TWICE", { align: "mid", size: 28, h: 50 });
          K.txt(svg, 540, 1462, "NOTIFICATIONS · PART 2", "lab mid");
          K.punch(tl, b, C.twice - 0.05, 1.05);
          K.punch(tl, p, C.same - 0.05, 1.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
