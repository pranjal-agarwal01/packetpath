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
          // Each request spends a token; when the bucket is empty, the request gets a 429.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg), req = el("g", {}, svg);
          TB.user(top, "USER");
          TB.api(top);
          TB.bucket(top);
          var toks = TB.tokens(top, 5);
          var t0 = C.request - 0.2, span = Math.max(0.3, (C.empty - t0) / 5);
          toks.slice().reverse().forEach(function (tok, k) {
            var t = t0 + k * span;
            TB.pass(tl, req, t);
            TB.spend(tl, tok, t + 0.2);
          });
          var empty = G.pill(svg, 540, 1060, "EMPTY", { align: "mid", size: 26, outline: true });
          TB.pop(tl, empty, C.empty - 0.05);
          TB.bounce(tl, req, C.rejected - 0.3);
          var no = TB.cross(svg, 540, 1180);
          tl.fromTo(no, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.rejected - 0.05);
          var code = G.pill(svg, 540, 1478, "429 · TOO MANY REQUESTS", { align: "mid", size: 28 });
          TB.pop(tl, code, C.r429 - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
