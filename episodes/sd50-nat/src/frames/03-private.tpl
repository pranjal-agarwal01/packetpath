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
          // Inside, each device gets a private address that only works at home.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          NT.house(svg, 130, 950, 1440, 270);
          var rows = [[260, "PHONE", "192.168.1.5"], [540, "LAPTOP", "192.168.1.8"], [820, "TV", "192.168.1.9"]];
          rows.forEach(function (r, i) {
            var g = el("g", {}, svg);
            if (i === 0) K.phone(g, r[0], 1270, null, 0.55);
            else if (i === 1) K.laptop(g, r[0], 1270, null, 0.6);
            else { el("rect", { x: r[0] - 55, y: 1240, width: 110, height: 66, rx: 6, class: "card-fg" }, g); }
            K.txt(g, r[0], 1360, r[1], "lab-fg mid sm");
            K.txt(g, r[0], 1400, r[2], "lab mid sm");
            K.pop(tl, g, C.device - 0.2 + i * 0.25);
          });
          K.popIn(tl, G.pill(svg, 540, 1110, "PRIVATE: ONLY WORKS AT HOME", { align: "mid", size: 24, h: 42, outline: true }), C.private - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
