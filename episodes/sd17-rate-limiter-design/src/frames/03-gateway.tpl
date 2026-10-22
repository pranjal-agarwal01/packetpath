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
          // Put it in front of your servers, often in the API gateway, so every request passes it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg), req = el("g", {}, svg);
          var n = RL.net(top, "slot");
          var gw = RL.gateway(svg);
          tl.fromTo(n.mid, { opacity: 1 }, { opacity: 0, duration: 0.25, immediateRender: false }, C.gateway - 0.35);
          tl.fromTo(gw, { opacity: 0, y: -16 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, C.gateway - 0.3);
          var lim = RL.chip(svg, RL.MID[0], 1172, "LIMITER");
          RL.pop(tl, lim, C.gateway + 0.15);
          [0, 1, 2].forEach(function (k) {
            RL.travel(tl, req, [RL.CLI[0] + 54, RL.CLI[1] - 10],
              [[[RL.MID[0] - 30, RL.MID[1] - 10], 0.32], [RL.srvIn(k), 0.32]], C.passes - 0.45 + k * 0.28);
          });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
