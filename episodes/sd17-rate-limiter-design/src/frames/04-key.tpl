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
          // What does it count? Requests per user, per API key, or per IP.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var n = RL.net(svg, "gateway");
          var lim = RL.chip(svg, RL.MID[0], 1172, "LIMITER");
          n.setAttribute("opacity", 0.4);
          var per = G.pill(svg, 540, 1060, "COUNT REQUESTS PER:", { align: "mid", size: 28, outline: true });
          RL.pop(tl, per, C.count - 0.1);
          var keys = [["USER ID", 235, C.user], ["API KEY", 455, C.key], ["IP", 655, C.ip]];
          keys.forEach(function (k) {
            var c = RL.chip(svg, k[1], 1460, k[0], { size: 30, h: 52 });
            RL.pop(tl, c, k[2] - 0.12);
          });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
