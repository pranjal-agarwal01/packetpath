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
          // Now either side can send a message any time. The server pushes news the moment it happens.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var e = WS.ends(svg, 1200);
          var p = WS.pipe(svg, 1200);
          var m1 = K.envelope(svg, 0, 0, 60, true), m2 = K.envelope(svg, 0, 0, 60, true);
          [m1, m2].forEach(function (m) { m.setAttribute("opacity", "0"); });
          K.travel(tl, m1, [360, 1200], [740, 1200], C.either - 0.1, 0.9);
          K.travel(tl, m2, [740, 1200], [360, 1200], C.any - 0.1, 0.9);
          var news = G.pill(svg, 550, 1380, "NEW MESSAGE!", { align: "mid", size: 28, h: 52 });
          K.popIn(tl, news, C.pushes - 0.1);
          K.pop(tl, K.txt(svg, 550, 1460, "THE MOMENT IT HAPPENS", "lab-fg mid sm"), C.moment - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
