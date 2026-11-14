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
          // At every prefix node, keep its top five suggestions, so one lookup answers the box.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var g = el("g", {}, svg);
          var r = AC.node(g, 250, 1060, "s", true);
          var y = AC.node(g, 250, 1190, "y", true);
          var s2 = AC.node(g, 250, 1320, "s", true);
          K.seg(g, [250, 1090], [250, 1160], "ln-fg");
          K.seg(g, [250, 1220], [250, 1290], "ln-fg");
          var card = K.sheet(svg, 380, 1220, 520, [{ t: "\"sys\" TOP 5", c: "lab-fg" }, { t: "system design", c: "k-code" }, { t: "sysadmin  …", c: "k-code-d" }], { lh: 48 });
          var link = K.arrow(svg, [290, 1320], [372, 1300]);
          K.pop(tl, card, C.top - 0.2);
          K.drawArrow(tl, link, C.top - 0.1, 0.25);
          K.popIn(tl, G.pill(svg, 640, 1120, "ONE LOOKUP", { align: "mid", size: 26, h: 46 }), C.lookup - 0.15);
          K.txt(svg, 930, 1478, "SIMPLIFIED", "lab end sm");
          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
