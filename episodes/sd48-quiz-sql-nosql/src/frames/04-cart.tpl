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
          // Three: a shopping cart, read and written by one key. Amazon's Dynamo paper is built around exactly that. NoSQL.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var kv = K.sheet(svg, 180, 1040, 720, [{ t: "KEY    cart:user-42", c: "k-code" }, { t: "VALUE  [book, mug, lamp]", c: "k-code-d" }]);
          K.pop(tl, kv, C.cart - 0.15);
          K.punch(tl, kv.rows[0], C.key - 0.05, 1.04);
          K.reveal(tl, K.txt(svg, 540, 1270, "ONE KEY IN, ONE CART OUT", "lab-fg mid"), C.key + 0.1);
          K.pop(tl, G.pill(svg, 540, 1345, "AMAZON DYNAMO PAPER, 2007", { align: "mid", size: 24, h: 44, outline: true }), C.dynamo - 0.12);
          K.popIn(tl, QS.answer(svg, "NOSQL"), C.nosql - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
