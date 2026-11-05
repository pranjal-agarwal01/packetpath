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
          // First, a method and a path: GET, and which page you want.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          // one line: GET spans x 230-288, /photos 308-445 (Geist Mono 32px)
          var req = K.sheet(svg, 200, 1060, 680, [{ t: "GET /photos" }]);
          var m = el("g", {}, svg), p = el("g", {}, svg);
          K.seg(m, [259, 1166], [259, 1226], "ln-fg");
          K.txt(m, 259, 1262, "METHOD", "lab-fg mid");
          K.seg(p, [376, 1166], [376, 1226], "ln-fg");
          K.txt(p, 376, 1262, "PATH", "lab-fg mid");
          K.pop(tl, m, C.method - 0.1);
          K.pop(tl, p, C.path - 0.1);
          K.punch(tl, req.rows[0], C.get - 0.05, 1.08);
          K.pop(tl, G.pill(svg, 540, 1420, "WHICH PAGE YOU WANT", { align: "mid", size: 26, h: 46, outline: true }), C.page - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
