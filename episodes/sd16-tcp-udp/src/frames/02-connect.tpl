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
          // TCP opens a connection first (a three-way handshake), then numbers every packet.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg), pk = el("g", {}, svg);
          TU.net(top);
          var hs = [TU.shake(svg, 1100, 1, "SYN"), TU.shake(svg, 1150, -1, "SYN-ACK"), TU.shake(svg, 1200, 1, "ACK")];
          hs.forEach(function (h, i) {
            var t = C.connection - 0.15 + i * 0.32;
            G.draw(tl, h.line, t, 0.3);
            tl.fromTo([h.head, h.tag], { opacity: 0 }, { opacity: 1, duration: 0.15 }, t + 0.22);
          });
          var slots = TU.slots(top, 3);
          [1, 2, 3].forEach(function (n, k) {
            TU.send(tl, TU.pkt(pk, n), k, C.numbers - 0.1 + k * 0.32, 0.9);
          });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
