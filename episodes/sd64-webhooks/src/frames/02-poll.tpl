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
          // Without one, your app keeps asking a payment provider: is it done yet? Most answers are no.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg);
          WH.ends(top);
          K.reveal(tl, K.txt(svg, 540, 1020, "POLLING", "lab-fg mid"), C.asking - 0.1);
          ["NO", "NO", "NO", "YES"].forEach(function (a, k) {
            var g = el("g", {}, svg), y = 1250 + k * 56;
            K.arrow(g, [300, y], [520, y], "ln");
            K.txt(g, 410, y - 12, "DONE?", "lab sm mid");
            K.txt(g, 640, y + 9, a, k < 3 ? "lab-fg mid" : "lab-fg mid");
            K.pop(tl, g, C.asking + k * 0.4);
          });
          K.pop(tl, G.pill(svg, 820, 1340, "MOSTLY NO", { align: "mid", size: 26, h: 46, outline: true }), C.no - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
