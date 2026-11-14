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
          // IPv4 has only about four billion addresses, so your provider usually gives your router just one.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var big = K.txt(svg, 540, 1110, "≈ 4.3 BILLION", "k-num");
          K.txt(svg, 540, 1170, "IPv4 ADDRESSES, IN TOTAL", "lab mid");
          K.popIn(tl, big, C.four - 0.12);
          var p = el("g", {}, svg);
          K.card(p, 270, 1350, 260, 110, null, { lit: true });
          K.txt(p, 270, 1360, "PROVIDER", "lab-fg mid");
          var ar = K.arrow(svg, [410, 1350], [610, 1350]);
          var r = NT.router(svg, 770, 1350, "YOUR ROUTER");
          K.pop(tl, p, C.provider - 0.2);
          K.drawArrow(tl, ar, C.gives - 0.1, 0.4);
          K.pop(tl, r, C.router - 0.15);
          K.popIn(tl, G.pill(svg, 520, 1290, "JUST ONE", { align: "mid", size: 24, h: 42 }), C.one - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
