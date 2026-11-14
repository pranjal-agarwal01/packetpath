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
          // Two to the ten is about a thousand. That's a kilobyte.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var p = el("g", {}, svg);
          K.txt(p, 360, 1230, "2", "k-big");
          K.txt(p, 430, 1160, "10", "k-num");
          K.pop(tl, p, C.two - 0.15);
          var eq = el("g", {}, svg);
          K.txt(eq, 600, 1215, "= 1,024", "k-code mid");
          K.pop(tl, eq, C.ten + 0.1);
          var ab = G.pill(svg, 540, 1330, "≈ A THOUSAND", { align: "mid", size: 30, h: 56 });
          K.popIn(tl, ab, C.thousand - 0.1);
          K.pop(tl, K.txt(svg, 540, 1450, "ONE KILOBYTE (KB)", "lab-fg mid"), C.kilobyte - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
