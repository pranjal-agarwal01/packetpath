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
          // Minutes 10-20: the big picture as boxes and arrows.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var b = IP.bar(svg, 1080, 2);
          IP.fill(tl, b, C.ten - 0.15);
          var d = IP.design(svg), B = d.b;
          [[B.client, C.clients], [B.server, C.servers], [B.db, C.database], [B.cache, C.cache]].forEach(function (p) {
            IP.pop(tl, p[0], p[1] - 0.12);
          });
          [B.a1, B.a2, B.a3].forEach(function (a, i) {
            tl.fromTo(a.head, { opacity: 0 }, { opacity: 1, duration: 0.1 }, C.boxes + 0.25 + i * 0.15);
            G.draw(tl, a.line, C.boxes - 0.05 + i * 0.15, 0.35);
          });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
