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
          // Horizontal: more machines behind a load balancer, sharing the traffic.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var srv = VH.three(svg, 540, 1240, 90, 250);
          K.pop(tl, srv, C.machines - 0.2);
          var lb = el("g", {}, svg);
          K.card(lb, 540, 1060, 320, 80, "LOAD BALANCER", { lit: true, size: 26 });
          K.pop(tl, lb, C.balancer - 0.2);
          var arr = el("g", {}, svg);
          [290, 540, 790].forEach(function (x) { K.arrow(arr, [540, 1102], [x, 1200], "ln"); });
          K.reveal(tl, arr, C.balancer);
          [290, 540, 790].forEach(function (x, k) {
            K.travel(tl, K.packet(svg, 18), [540, 1100], [x, 1200], C.sharing - 0.1 + k * 0.12, 0.5);
          });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
