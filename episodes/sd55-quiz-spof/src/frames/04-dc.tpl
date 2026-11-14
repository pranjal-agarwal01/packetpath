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
          // Three: everything runs in one data center. One power or network outage takes it all down.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var dc = el("g", {}, svg);
          el("rect", { x: 200, y: 1030, width: 680, height: 330, rx: 18, class: "sp-dc" }, dc);
          K.txt(dc, 540, 1080, "ONE DATA CENTER", "lab-fg mid");
          var inside = el("g", {}, svg);
          [330, 540, 750].forEach(function (x) { K.server(inside, x, 1170, 60, null); });
          K.pop(tl, dc, C.data - 0.15);
          SP.answer(tl, svg, 860, 1050, 0, C.outage);
          K.fade(tl, inside, C.down - 0.1, 1, 0.25, 0.4);
          K.pop(tl, G.pill(svg, 540, 1440, "POWER OR NETWORK OUT: ALL DOWN", { align: "mid", size: 24, h: 46 }), C.down - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
