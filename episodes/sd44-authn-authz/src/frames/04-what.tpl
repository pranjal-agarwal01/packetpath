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
          // Authorization asks the next thing: what are you allowed to do? It's checked on every request.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var q = G.pill(svg, 540, 1060, "WHAT ARE YOU ALLOWED TO DO?", { align: "mid", size: 28, h: 52 });
          K.pop(tl, q, C.what - 0.15);
          var rows = ["GET  /posts", "POST /posts", "GET  /admin"].map(function (t, k) { return AU.req(svg, 1180 + k * 100, t); });
          rows.forEach(function (r, k) { K.pop(tl, r, C.allowed - 0.1 + k * 0.15); });
          [K.check(svg, 830, 1180, 20), K.check(svg, 830, 1280, 20), K.cross(svg, 830, 1380, 20)].forEach(function (m, k) {
            K.popIn(tl, m, C.checked - 0.05 + k * 0.25);
          });
          K.reveal(tl, K.txt(svg, 540, 1470, "EVERY REQUEST, EVERY TIME", "lab-fg mid"), C.every - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
