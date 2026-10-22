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
          // In quiet, off-peak hours, those boxes fill up with shows people are likely to watch.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg), chips = el("g", {}, svg);
          NF.building(top, 170, 1040, 910, 1410, "YOUR INTERNET PROVIDER");
          var b1 = NF.box(top, 410, 1300, 84, "BOX"), b2 = NF.box(top, 670, 1300, 84, "BOX");
          var off = G.pill(svg, 540, 1462, "OFF-PEAK HOURS", { align: "mid", size: 28, outline: true });
          NF.pop(tl, off, C.offpeak - 0.05);
          // shows (film frames) drop in and sit on top of the boxes
          var spots = [[385, 1188], [437, 1188], [645, 1188], [697, 1188]];
          spots.forEach(function (s, k) {
            var f = NF.film(chips);
            var t = C.fill - 0.1 + k * Math.max(0.16, (C.watch - C.fill) / 5);
            tl.fromTo(f, { x: s[0], y: s[1] - 110, opacity: 0 }, { x: s[0], y: s[1], opacity: 1, duration: 0.45, ease: "power2.out" }, t);
          });
          tl.fromTo([b1.hi, b2.hi], { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.watch - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
