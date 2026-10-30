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
          // The fix: the two counters become one, kept in a fast in-memory store like Redis.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), mid = el("g", {}, svg), top = el("g", {}, svg);
          var n = RS.net(top, lines, "none");
          var st = RS.store(mid, "REDIS · IN MEMORY");
          var w = [], c = [];
          [0, 1].forEach(function (k) {
            var y0 = RS.SY[k];
            w.push(RS.seg(lines, [RS.SX + 50, y0], [RS.CX - RS.CW / 2, y0]));
            c.push(RS.card(top, RS.CX, y0, ["COUNTER"]));
          });
          // the two counters slide together into one; both servers now wire to it
          var tm = C.one - 0.1;
          [0, 1].forEach(function (k) {
            var y0 = RS.SY[k], x0 = RS.SX + 50, x1 = RS.CX - RS.CW / 2;
            tl.fromTo(c[k], { y: 0 }, { y: RS.STY - y0, duration: 0.6, ease: "power2.inOut", immediateRender: false }, tm);
            tl.fromTo(w[k], { attr: { d: "M" + x0 + " " + y0 + "L" + x1 + " " + y0 } },
              { attr: { d: "M" + x0 + " " + y0 + "L" + x1 + " " + RS.STY }, duration: 0.6, ease: "power2.inOut", immediateRender: false }, tm);
          });
          tl.fromTo(c[1], { opacity: 1 }, { opacity: 0, duration: 0.15, immediateRender: false }, tm + 0.48);
          // (the step tag already reads ONE SHARED COUNTER, so the pill says what changed)
          var one = G.pill(svg, 540, 1040, "BOTH SERVERS, ONE COUNT", { align: "mid", size: 30, h: 54 });
          RS.pop(tl, one, Math.max(tm + 0.65, C.counter - 0.1));
          // the store appears around the one counter
          tl.fromTo(st, { opacity: 0, scale: 0.94, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.45, ease: "power3.out" }, C.inmemory - 0.25);
          RS.pulse(tl, st.label, C.redis - 0.05, 1.08);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
