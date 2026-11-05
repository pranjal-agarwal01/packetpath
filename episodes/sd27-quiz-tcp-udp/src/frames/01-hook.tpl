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
          // Hook (and the cover): TCP or UDP, five apps, you pick. Everything is on screen at frame 1.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var tcp = QT.option(svg, 325, "TCP", "RELIABLE, IN ORDER");
          var udp = QT.option(svg, 755, "UDP", "FAST, NO RESENDS");
          var qs = [0, 1, 2, 3, 4].map(function (k) { return K.qmark(svg, 300 + k * 120, 1325); });
          var pick = G.pill(svg, 540, 1450, "5 APPS · YOU PICK", { align: "mid", size: 30, h: 54 });
          K.punch(tl, tcp, C.tcp - 0.05, 1.05);
          K.punch(tl, udp, C.udp - 0.05, 1.05);
          qs.forEach(function (q, k) { K.punch(tl, q, C.five - 0.05 + k * 0.06, 1.15); });
          K.punch(tl, pick, C.pick - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
