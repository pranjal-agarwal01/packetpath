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
          // Five: a product catalog where every item has different fields. A document store fits. Often NoSQL.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var a = K.sheet(svg, 140, 1040, 380, [{ t: "{ name: shirt", c: "k-code" }, { t: "  size: M", c: "k-code-d" }, { t: "  color: blue }", c: "k-code-d" }], { lh: 48 });
          var b = K.sheet(svg, 560, 1040, 380, [{ t: "{ name: novel", c: "k-code" }, { t: "  pages: 320", c: "k-code-d" }, { t: "  author: … }", c: "k-code-d" }], { lh: 48 });
          K.pop(tl, a, C.catalog - 0.15);
          K.pop(tl, b, C.different - 0.15);
          K.pop(tl, G.pill(svg, 540, 1330, "ONE DOCUMENT PER ITEM", { align: "mid", size: 24, h: 44, outline: true }), C.document - 0.12);
          K.popIn(tl, QS.answer(svg, "OFTEN NOSQL"), C.often - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
