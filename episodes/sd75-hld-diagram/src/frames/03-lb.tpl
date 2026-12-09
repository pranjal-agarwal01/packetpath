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
          // Then a load balancer, spreading traffic across stateless app servers.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          HD.client(svg);
          var l = HD.lb(svg);
          K.pop(tl, l, C.load - 0.15);
          var a = HD.app(svg);
          K.pop(tl, a, C.app - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1420, "STATELESS: ANY ONE CAN ANSWER", { align: "mid", size: 26, h: 48 }), C.stateless - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
