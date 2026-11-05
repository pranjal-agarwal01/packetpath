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
          // It balances load, handles HTTPS and caching, and you never see the servers behind it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg);
          var px = PX.proxy(svg, 460, 1150, "REVERSE PROXY", 310);
          var back = el("g", {}, svg);
          [1050, 1150, 1250].forEach(function (y) { K.server(back, 870, y - 8, 60, null); });
          [1050, 1150, 1250].forEach(function (y) { K.seg(lines, [615, 1150], [822, y], "ln-dim"); });
          [[C.balances, "LOAD BALANCING", 250], [C.https, "HTTPS", 480], [C.caching, "CACHING", 690]].forEach(function (r) {
            K.pop(tl, PX.chip(svg, r[2], 1330, r[1]), r[0] - 0.15);
          });
          K.fade(tl, back, C.never - 0.1, 1, 0.25, 0.4);
          K.pop(tl, K.txt(svg, 870, 1350, "HIDDEN", "lab-fg mid"), C.never);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
