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
          // A forward proxy sits in front of clients, like every laptop on an office network.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg);
          var office = el("rect", { x: 110, y: 1030, width: 330, height: 400, rx: 18, class: "k-dash" }, svg);
          office.setAttribute("style", "fill: none");
          [1110, 1230, 1350].forEach(function (y) { K.laptop(svg, 275, y, null, 0.6); });
          [1110, 1230, 1350].forEach(function (y) { K.seg(lines, [345, y], [520, 1230], "ln"); });
          var px = PX.proxy(svg, 680, 1230, "FORWARD PROXY", 310);
          K.pop(tl, px, C.proxy - 0.15);
          K.pop(tl, K.txt(svg, 680, 1320, "IN FRONT OF CLIENTS", "lab-fg mid sm"), C.clients - 0.15);
          K.pop(tl, K.txt(svg, 275, 1470, "OFFICE NETWORK", "lab-fg mid"), C.office - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
