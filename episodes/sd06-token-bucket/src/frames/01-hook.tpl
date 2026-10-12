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
          // Hook (and the cover): a bot floods the API with a thousand requests a second.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          TB.seg(lines, [244, 1250], [810, 1262], "ln");
          TB.user(top, "BOT");
          var a = TB.api(top);
          var rate = G.pill(svg, 527, 1160, "1,000 REQUESTS / SECOND", { align: "mid", size: 28 });
          // a dense stream that is already flowing at frame 1 (frame 1 is the cover)
          var K = 9, X0 = 250, X1 = 800, ps = [];
          for (var i = 0; i < K; i++) { var p = TB.packet(req); p.setAttribute("opacity", 1); ps.push(p); }
          var S = { p: 0 };
          function draw() {
            for (var i = 0; i < K; i++) {
              var f = ((i / K) + S.p) % 1, x = X0 + f * (X1 - X0), y = 1250 + f * 12;
              ps[i].setAttribute("transform", "translate(" + x.toFixed(1) + " " + y.toFixed(1) + ")");
            }
          }
          draw();
          tl.fromTo(S, { p: 0 }, { p: C.dur * 0.9, duration: C.dur, ease: "none", onUpdate: draw }, 0);
          G.punches(tl, svg, []);
          tl.fromTo(rate, { scale: 1, transformOrigin: "50% 50%" }, { scale: 1.1, duration: 0.15, ease: "power2.out", immediateRender: false }, C.thousand);
          tl.fromTo(rate, { scale: 1.1, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, C.thousand + 0.15);
          tl.fromTo(a.ok, { opacity: 1 }, { opacity: 0, duration: 0.3, immediateRender: false }, C.survive - 0.05);
          tl.fromTo(a.dead, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.survive - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
