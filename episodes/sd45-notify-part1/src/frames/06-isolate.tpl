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
          // If SMS gets slow, only the SMS queue backs up. Push and email keep flowing.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var qs = [["PUSH", 1080], ["SMS", 1230], ["EMAIL", 1380]].map(function (r) { return NT.tube(svg, 300, 760, r[1], 6, r[0]); });
          qs[0].boxes.slice(2).concat(qs[2].boxes.slice(2)).forEach(function (b) { b.setAttribute("opacity", "0.15"); });
          var slow = K.cross(svg, 840, 1230, 24);
          K.popIn(tl, slow, C.slow - 0.1);
          K.pop(tl, K.txt(svg, 530, 1300, "BACKED UP", "lab-fg mid sm"), C.backs - 0.15);
          var ok = el("g", {}, svg);
          K.check(ok, 840, 1080, 22);
          K.check(ok, 840, 1380, 22);
          K.pop(tl, ok, C.flowing - 0.2);
          K.pop(tl, G.pill(svg, 540, 1490, "ONE SLOW CHANNEL STAYS IN ITS LANE", { align: "mid", size: 24, h: 44, outline: true }), C.flowing + 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
