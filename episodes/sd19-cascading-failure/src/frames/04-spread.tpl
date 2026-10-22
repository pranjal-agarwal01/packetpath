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
          // Now A is slow too, so whatever calls A piles up: the failure climbs.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          var c = CF.svc(top, 230, "CALLER", 30), a = CF.svc(top, 540, "A"), b = CF.svc(top, 850, "B");
          CF.link(lines, c, a); CF.link(lines, a, b);
          CF.slowNow(b);
          CF.goSlow(tl, a, C.slow - 0.1);
          var chips = CF.pile(svg, 230, 5);
          CF.stack(tl, chips, C.whatever - 0.1, Math.max(0.14, (C.piles + 0.3 - C.whatever) / 5));
          CF.goSlow(tl, c, C.piles + 0.2);
          var climb = G.pill(svg, 540, 1440, "← THE FAILURE CLIMBS", { align: "mid", size: 28 });
          CF.pop(tl, climb, C.climbs - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
