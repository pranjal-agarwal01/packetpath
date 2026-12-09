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
          // Hook (and the cover): you click Forgot password, a link lands in your inbox; five rules keep it safe.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var card = FP.signin(svg, 360, 1110);
          var mail = el("g", {}, svg);
          K.envelope(mail, 850, 1110, 170, true);
          K.txt(mail, 850, 1210, "RESET LINK", "lab-fg mid sm");
          var ar = K.arrow(svg, [600, 1110], [745, 1110], "ln");
          var p = G.pill(svg, 540, 1380, "FIVE RULES KEEP IT SAFE", { align: "mid", size: 30, h: 54 });
          K.punch(tl, card, C.forgot - 0.05, 1.04);
          K.punch(tl, mail, C.inbox - 0.05, 1.08);
          K.punch(tl, p, C.five - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
