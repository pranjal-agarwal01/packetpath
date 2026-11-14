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
          // When something happens, like a payment succeeding, the provider sends a POST to that URL with the details.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          WH.ends(top);
          K.pop(tl, G.pill(svg, 815, 1270, "PAYMENT SUCCEEDED", { align: "mid", size: 22, h: 40, outline: true }), C.payment - 0.12);
          var ar = K.arrow(lines, [760, 1110], [300, 1110]);
          K.drawArrow(tl, ar, C.sends - 0.1, 0.5);
          K.reveal(tl, K.txt(svg, 530, 1090, "POST /hooks/pay", "lab-fg mid sm"), C.post - 0.1);
          var j = K.sheet(svg, 150, 1330, 560, [{ t: "{ type: payment.succeeded", c: "k-code" }, { t: "  amount, id … }", c: "k-code-d" }], { lh: 48 });
          K.pop(tl, j, C.details - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
