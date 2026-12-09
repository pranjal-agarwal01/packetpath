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
          // Start with one. Split a piece out when it truly needs to.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var m = MS.mono(svg, 330, 1140, 380, 300, "START HERE");
          K.pop(tl, m, C.start - 0.15);
          var pc = K.card(svg, 330, 1235, 320, 56, "SEARCH", { lit: true, size: 24 });
          pc.t.setAttribute("data-layout-allow-overlap", "");
          K.fade(tl, m.rows[2], C.split - 0.1, 1, 0, 0.1);
          tl.fromTo(pc, { opacity: 0 }, { opacity: 1, duration: 0.1 }, K.at(C.split - 0.1));
          tl.fromTo(pc, { x: 0 }, { x: 480, duration: 0.7, ease: "power2.inOut", immediateRender: false }, K.at(C.piece - 0.1));
          K.reveal(tl, K.txt(svg, 810, 1300, "ITS OWN SERVICE", "lab mid sm"), C.outof + 0.4);
          K.popIn(tl, G.pill(svg, 540, 1440, "ONLY WHEN IT TRULY NEEDS TO", { align: "mid", size: 26, h: 50 }), C.truly - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
