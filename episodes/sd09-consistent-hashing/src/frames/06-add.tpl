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
          // Add a fifth server: only the keys in its slice move. The rest stay put.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var hi = el("g", {}, svg), top = el("g", {}, svg);
          CH.ring(top);
          var KEYS = [50, 80, 130, 160, 190, 235, 250, 320, 345], SRV = [[30, "S0"], [110, "S1"], [220, "S2"], [300, "S3"]];
          SRV.forEach(function (s) { CH.node(top, s[0], s[1]); });
          var slice = el("path", { d: CH.arc(220, 270), class: "slice" }, hi);
          slice.setAttribute("opacity", 0);
          var s4 = CH.node(top, 270, "S4");
          tl.fromTo(s4, { opacity: 0, scale: 0.6, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }, C.fifth - 0.1);
          KEYS.forEach(function (a) {
            var d = CH.rdot(top, a);
            if (a > 220 && a <= 270) {
              var lit = CH.rdot(top, a, "kdot-on");
              lit.setAttribute("opacity", 0);
              CH.show(tl, lit, C.slice, 0.25);
            }
          });
          CH.show(tl, slice, C.slice - 0.1, 0.3);
          var only = G.pill(svg, 540, 1478, "ONLY ITS SLICE MOVES", { align: "mid", size: 28 });
          var rest = G.pill(svg, 540, 1478, "THE REST STAY PUT", { align: "mid", size: 28, outline: true });
          CH.pop(tl, only, C.slice - 0.05);
          CH.swap(tl, only, rest, C.rest - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
