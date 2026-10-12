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
          // The classic design: a token bucket, one per user.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg);
          var b = TB.bucket(top);
          var toks = TB.tokens(top, 5);
          var lab = el("text", { x: 540, y: 1450, class: "lab-fg mid" }, top);
          lab.textContent = "TOKEN BUCKET";
          tl.fromTo([b, lab], { opacity: 0 }, { opacity: 1, duration: 0.4 }, C.token - 0.2);
          toks.forEach(function (t, k) { TB.fill(tl, t, C.tokens - 0.3 + k * 0.12); });
          var per = G.pill(svg, 540, 1060, "ONE BUCKET PER USER", { align: "mid", size: 26 });
          TB.pop(tl, per, C.every - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
