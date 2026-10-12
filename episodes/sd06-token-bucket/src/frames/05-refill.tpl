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
          // Tokens drip back in at a steady rate.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg);
          TB.bucket(top);
          var toks = TB.tokens(top, 4);
          toks.forEach(function (t) { t.setAttribute("opacity", 0); });
          var step = Math.max(0.6, (C.second_e - C.drip) / 4);
          toks.forEach(function (t, k) { TB.fill(tl, t, C.drip - 0.1 + k * step); });
          var rate = G.pill(svg, 540, 1478, "+1 TOKEN EVERY SECOND", { align: "mid", size: 28 });
          TB.pop(tl, rate, C.one - 0.1);
          var steady = G.pill(svg, 540, 1060, "STEADY REFILL", { align: "mid", size: 26, outline: true });
          TB.pop(tl, steady, C.steady - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
