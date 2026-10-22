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
          // The simple way: hash the key, mod the number of servers, and that's its server.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg), mv = el("g", {}, svg);
          var ss = [0, 1, 2, 3].map(function (k) { return CH.server(top, k); });
          var hi = el("g", { class: "hi", opacity: 0 }, top);
          G.wire(hi, G.box(G.iso({ ox: CH.ROWX[3], oy: CH.ROWY, k: 1 }), [-30, 0, -30], [60, 60, 60]), { fill: true });
          var a = G.pill(svg, 540, 1080, "hash(key) = 7", { align: "mid", size: 30 });
          var b = G.pill(svg, 540, 1080, "7 mod 4 = 3", { align: "mid", size: 30 });
          CH.pop(tl, a, C.hash - 0.1);
          CH.swap(tl, a, b, C.mod);
          var k = CH.dot(mv, 540, 1150, "kdot-on");
          tl.fromTo(k, { opacity: 0 }, { opacity: 1, duration: 0.2 }, C.hash);
          tl.fromTo(k, { x: 0, y: 0 }, { x: CH.ROWX[3] - 540, y: CH.ROWY - 60 - 1150, duration: 0.55, ease: "power1.inOut", immediateRender: false }, C.servers - 0.3);
          CH.show(tl, hi, C.servers + 0.2, 0.3);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
