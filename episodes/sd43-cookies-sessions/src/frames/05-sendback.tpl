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
          // On every later request to that site, the browser sends the cookie back automatically.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), mv = el("g", {}, svg);
          K.seg(lines, [330, 1170], [760, 1170], "ln");
          K.browser(svg, 220, 1170, 200, 150, null);
          CK.cookie(svg, 220, 1185, 34, null);
          K.server(svg, 870, 1140, 90, "SITE");
          [C.every, C.request, C.sends].forEach(function (t) { K.travel(tl, K.packet(mv), [340, 1140], [760, 1140], t - 0.1, 0.55); });
          K.pop(tl, CK.header(svg, 540, 1330, "Cookie: sid=7f3a9c2e", 520), C.cookie - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1440, "AUTOMATICALLY", { align: "mid", size: 28, h: 50 }), C.automatically - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
