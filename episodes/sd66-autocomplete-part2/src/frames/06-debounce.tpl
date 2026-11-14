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
          // And on the phone or browser, wait for a short pause in typing before asking, not every letter.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var b = AC.box(svg, 540, 1040, 640, "system d");
          var axis = el("path", { d: "M170 1240H910", class: "ln" }, svg);
          var keys = el("g", {}, svg);
          [200, 250, 300, 350, 400, 450, 500, 550].forEach(function (x) { el("rect", { x: x - 14, y: 1200, width: 28, height: 28, rx: 5, class: "card-fg" }, keys); });
          K.txt(keys, 370, 1180, "KEYSTROKES", "lab mid sm");
          K.pop(tl, keys, C.typing - 0.3);
          var gap = el("g", {}, svg);
          el("path", { d: "M570 1214H730", class: "dash" }, gap);
          K.txt(gap, 650, 1190, "PAUSE", "lab-fg mid sm");
          K.pop(tl, gap, C.pause - 0.2);
          var req = el("g", {}, svg);
          K.arrow(req, [760, 1240], [760, 1340]);
          G.pill(req, 760, 1380, "1 REQUEST", { align: "mid", size: 26, h: 46 });
          K.pop(tl, req, C.asking - 0.2);
          var no = el("g", {}, svg);
          K.cross(no, 230, 1330, 18);
          K.txt(no, 260, 1340, "NOT ONE PER LETTER", "lab-fg");
          K.pop(tl, no, C.letter - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
