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
          // Hook (and the cover): forward or reverse proxy? One question tells you which.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg);
          K.laptop(svg, 190, 1110, null, 0.7);
          var a = PX.proxy(svg, 540, 1110, "PROXY ?", 200);
          K.cloud(svg, 880, 1110, null, 0.7);
          K.arrow(lines, [270, 1110], [430, 1110], "ln");
          K.arrow(lines, [650, 1110], [800, 1110], "ln");
          K.cloud(svg, 200, 1310, null, 0.7);
          var b = PX.proxy(svg, 540, 1310, "PROXY ?", 200);
          K.server(svg, 880, 1300, 70, null);
          K.arrow(lines, [280, 1310], [430, 1310], "ln");
          K.arrow(lines, [650, 1310], [810, 1310], "ln");
          var q = G.pill(svg, 540, 1450, "ONE QUESTION TELLS YOU WHICH", { align: "mid", size: 30, h: 54 });
          K.punch(tl, a, C.forward - 0.05, 1.06);
          K.punch(tl, b, C.reverse - 0.05, 1.06);
          K.punch(tl, q, C.question - 0.05, 1.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
