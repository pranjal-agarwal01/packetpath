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
          // Hook (and the cover): your tap doesn't move money; it asks one question across four companies.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var c = CP.card(svg, 540, 1060, 1.3);
          var q = K.qmark(svg, 660, 1010, 26);
          var parties = el("g", {}, svg);
          CP.row(parties, 1260, [1, 2, 3]);
          var no = G.pill(svg, 540, 1450, "NO MONEY MOVES YET", { align: "mid", size: 30, h: 54 });
          K.punch(tl, no, C.money - 0.05, 1.06);
          K.punch(tl, q, C.question - 0.05, 1.15);
          K.punch(tl, parties, C.four - 0.05, 1.03);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
