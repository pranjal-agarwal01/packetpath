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
          // Hook (and the cover): you post a photo, and friends see it in seconds. Part one: where it's stored.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var ph = NF.phonePhoto(svg, 230, 1100, "YOU POST");
          var ar = K.arrow(svg, [330, 1100], [600, 1100], "ln");
          var fr = el("g", {}, svg);
          [[740, 1000], [880, 1080], [740, 1190]].forEach(function (p) { K.person(fr, p[0], p[1], 0.6); });
          K.txt(fr, 810, 1310, "FRIENDS", "lab-fg mid");
          var p = G.pill(svg, 540, 1440, "PART 1: WHERE IT'S STORED", { align: "mid", size: 30, h: 54 });
          K.punch(tl, ph, C.photo - 0.05, 1.05);
          K.punch(tl, fr, C.friends - 0.05, 1.05);
          K.punch(tl, p, C.stored - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
