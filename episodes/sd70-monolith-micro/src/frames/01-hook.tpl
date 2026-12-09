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
          // Hook (and the cover): Netflix once ran as one big program; now it's hundreds of services. Which should you build?
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var a = el("g", {}, svg);
          el("rect", { x: 140, y: 980, width: 300, height: 260, rx: 16, class: "card-fg" }, a);
          K.txt(a, 290, 1122, "ONE APP", "lab-fg mid");
          K.txt(a, 290, 1300, "NETFLIX, THEN", "lab mid sm");
          var ar = K.arrow(svg, [470, 1110], [600, 1110], "ln");
          var b = el("g", {}, svg);
          for (var r = 0; r < 4; r++) for (var c = 0; c < 4; c++)
            el("rect", { x: 640 + c * 72, y: 984 + r * 66, width: 54, height: 50, rx: 8, class: (r + c) % 3 ? "card" : "card-fg" }, b);
          K.txt(b, 782, 1300, "NETFLIX, NOW", "lab mid sm");
          var p = G.pill(svg, 540, 1430, "WHICH SHOULD YOU BUILD?", { align: "mid", size: 30, h: 54 });
          K.punch(tl, a, C.one - 0.05, 1.05);
          K.punch(tl, b, C.hundreds - 0.05, 1.05);
          K.punch(tl, p, C.build - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
