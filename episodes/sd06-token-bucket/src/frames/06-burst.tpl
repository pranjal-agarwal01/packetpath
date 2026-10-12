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
          // Spare tokens let short bursts through, but the average stays capped.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg), req = el("g", {}, svg);
          TB.user(top, "USER");
          TB.api(top);
          TB.bucket(top);
          var toks = TB.tokens(top, 5);
          var spare = G.pill(svg, 540, 1060, "5 SPARE TOKENS", { align: "mid", size: 26, outline: true });
          TB.pop(tl, spare, C.spare - 0.05);
          // a burst: four requests back to back, all fine
          toks.slice(1).reverse().forEach(function (tok, k) {
            var t = C.bursts - 0.2 + k * 0.17;
            TB.pass(tl, req, t);
            TB.spend(tl, tok, t + 0.2);
          });
          var ok = G.pill(svg, 540, 1478, "SHORT BURSTS: FINE", { align: "mid", size: 28 });
          TB.pop(tl, ok, C.fine - 0.1);
          // then the pace drops to the refill rate
          tl.fromTo(ok, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, C.average - 0.15);
          var avg = G.pill(svg, 540, 1478, "AVERAGE: CAPPED", { align: "mid", size: 28 });
          TB.pop(tl, avg, C.average);
          TB.pass(tl, req, C.capped - 0.3);
          TB.spend(tl, toks[0], C.capped - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
