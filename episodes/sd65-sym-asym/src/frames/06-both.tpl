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
          // So HTTPS uses both: asymmetric math to agree on a shared key, then symmetric for everything after.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var b = K.browser(svg, 200, 1130, 200, 140, "BROWSER");
          var s = K.server(svg, 880, 1080, 100, "SERVER");
          var hs = el("g", {}, svg);
          K.arrow(hs, [310, 1100], [800, 1100], "ln");
          K.arrow(hs, [800, 1150], [310, 1150], "ln");
          K.txt(hs, 555, 1080, "ASYMMETRIC MATH", "lab mid sm");
          K.pop(tl, hs, C.asymmetric - 0.2);
          var sk = el("g", {}, svg);
          K.key(sk, 200, 1320, 1.1);
          K.key(sk, 880, 1320, 1.1);
          K.txt(sk, 540, 1330, "SAME SHARED KEY, NEVER SENT", "lab-fg mid sm");
          K.pop(tl, sk, C.shared - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1460, "THEN SYMMETRIC FOR EVERYTHING", { align: "mid", size: 26, h: 48 }), C.symmetric - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
