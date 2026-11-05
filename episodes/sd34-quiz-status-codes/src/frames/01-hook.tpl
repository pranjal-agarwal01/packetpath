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
          // Hook (and the cover): five status codes; name all five before I do.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var cards = ["200", "301", "404", "429", "503"].map(function (t, k) { return SC.code(svg, 200 + k * 170, t); });
          var qs = [0, 1, 2, 3, 4].map(function (k) { return K.qmark(svg, 200 + k * 170, 1300, 22); });
          var name = G.pill(svg, 540, 1450, "NAME ALL FIVE", { align: "mid", size: 30, h: 54 });
          cards.forEach(function (c, k) { K.punch(tl, c, C.codes - 0.1 + k * 0.07, 1.06); });
          K.punch(tl, name, C.name - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
