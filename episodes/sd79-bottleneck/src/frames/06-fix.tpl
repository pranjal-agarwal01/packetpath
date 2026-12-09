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
          // Fix it, with a cache, replicas or sharding, then look for the next one.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.txt(svg, 540, 1040, "FIX THE DATABASE", "lab-fg mid");
          [[C.cache, "CACHE", "SKIP HOT READS"], [C.replicas, "REPLICAS", "SPREAD THE READS"], [C.sharding, "SHARDING", "SPLIT THE DATA"]].forEach(function (r, k) {
            var g = el("g", {}, svg), y = 1130 + k * 105;
            el("rect", { x: 200, y: y - 42, width: 680, height: 84, rx: 14, class: "card-fg" }, g);
            K.txt(g, 240, y + 10, r[1], "lab-fg");
            K.txt(g, 840, y + 10, r[2], "lab end sm");
            K.pop(tl, g, r[0] - 0.15);
          });
          K.pop(tl, G.pill(svg, 540, 1460, "THEN FIND THE NEXT ONE", { align: "mid", size: 28, h: 50, outline: true }), C.next - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
