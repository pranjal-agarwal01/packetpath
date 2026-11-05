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
          // That secret becomes the keys, and everything after is encrypted, in just one round trip.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), mv = el("g", {}, svg);
          TL.ends(svg);
          K.seg(lines, [310, 1150], [770, 1150], "ln-fg");
          var lk = el("g", {}, svg);
          K.lock(lk, 540, 1150, 1);
          K.popIn(tl, lk, C.encrypted - 0.15);
          [0, 1, 2].forEach(function (k) {
            var p = K.packet(mv, 18);
            K.travel(tl, p, [330, 1205], [750, 1205], C.everything - 0.1 + k * 0.35, 0.8);
          });
          K.popIn(tl, G.pill(svg, 540, 1420, "TLS 1.3: ONE ROUND TRIP", { align: "mid", size: 30, h: 54 }), C.round - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
