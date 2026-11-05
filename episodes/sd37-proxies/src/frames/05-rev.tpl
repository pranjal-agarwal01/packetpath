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
          // A reverse proxy sits in front of servers. You connect to it, and it picks a server.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg);
          var px = PX.proxy(svg, 530, 1230, "REVERSE PROXY", 310);
          var ys = [1090, 1230, 1370];
          var srv = ys.map(function (y) { return K.server(svg, 890, y - 10, 70, null); });
          ys.forEach(function (y) { K.seg(lines, [685, 1230], [830, y], "ln"); });
          var picked = K.seg(lines, [685, 1230], [830, ys[1]], "ln-fg");
          K.laptop(svg, 160, 1220, "YOU", 0.7);
          var a = K.arrow(svg, [240, 1230], [366, 1230]);
          K.pop(tl, px, C.reverse - 0.15);
          K.drawArrow(tl, a, C.connect - 0.15, 0.35);
          K.light(tl, srv[1], C.picks - 0.1);
          K.reveal(tl, picked, C.picks - 0.1);
          K.pop(tl, G.pill(svg, 530, 1340, "IT PICKS A SERVER", { align: "mid", size: 24, h: 44, outline: true }), C.picks);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
