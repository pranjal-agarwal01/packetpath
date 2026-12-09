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
          // Consistent: rules like no negative balance still hold after.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var rule = K.card(svg, 540, 1080, 760, 100, "RULE: NO NEGATIVE BALANCE", { lit: true, size: 30 });
          K.pop(tl, rule, C.rules - 0.15);
          var bad = el("g", {}, svg);
          K.txt(bad, 200, 1250, "YOU: 300 - 500 = -200", "k-code-d");
          K.cross(bad, 880, 1240, 22);
          K.pop(tl, bad, C.negative - 0.1);
          K.pop(tl, G.pill(svg, 540, 1400, "REFUSED. THE RULE STILL HOLDS", { align: "mid", size: 26, h: 48, outline: true }), C.hold - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
