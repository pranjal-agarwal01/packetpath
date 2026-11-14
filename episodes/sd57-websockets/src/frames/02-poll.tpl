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
          // Polling means the browser keeps asking, anything new? Most answers are no, and each one costs a request.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var e = WS.ends(svg, 1230);
          var rows = el("g", {}, svg);
          for (var i = 0; i < 4; i++) {
            var y = 1060 + i * 70, r = el("g", {}, rows);
            K.arrow(r, [320, y], [780, y], "ln");
            K.txt(r, 550, y - 14, "ANYTHING NEW?", "lab mid sm");
            K.pop(tl, r, C.asking - 0.2 + i * 0.35);
          }
          var no = el("g", {}, svg);
          K.txt(no, 550, 1400, "NO · NO · NO · NO", "lab-fg mid");
          K.pop(tl, no, C.no - 0.2);
          K.pop(tl, G.pill(svg, 550, 1480, "EACH ONE COSTS A REQUEST", { align: "mid", size: 26, h: 46, outline: true }), C.costs - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
