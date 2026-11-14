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
          // The server answers 101, switching protocols, and the connection stays open.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var e = WS.ends(svg, 1120);
          var a = K.arrow(svg, [780, 1120], [320, 1120]);
          K.drawArrow(tl, a, C.answers - 0.15);
          var code = G.pill(svg, 550, 1260, "101 SWITCHING PROTOCOLS", { align: "mid", size: 30, h: 56 });
          K.popIn(tl, code, C.r101 - 0.1);
          var p = WS.pipe(svg, 1400);
          G.draw(tl, p.line, K.at(C.open - 0.3), 0.6);
          K.pop(tl, K.txt(svg, 550, 1470, "STAYS OPEN", "lab-fg mid"), C.open - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
