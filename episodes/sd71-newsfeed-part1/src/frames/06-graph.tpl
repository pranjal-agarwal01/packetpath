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
          // A follows table knows who should see it. Delivery is part two.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var sh = K.sheet(svg, 140, 1000, 460, [{ t: "FOLLOWS", c: "lab-fg" }, { t: "ana  -> you" }, { t: "raj  -> you" },
            { t: "kim  -> you" }]);
          K.pop(tl, sh, C.follows - 0.15);
          var ar = K.arrow(svg, [620, 1130], [740, 1130], "ln");
          K.reveal(tl, ar, C.who - 0.1);
          var fd = K.card(svg, 830, 1130, 180, 150, "FEEDS", { dash: true, size: 28 });
          K.reveal(tl, fd, C.see - 0.1);
          K.pop(tl, G.pill(svg, 540, 1440, "DELIVERY: PART 2", { align: "mid", size: 30, h: 54, outline: true }), C.delivery - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
