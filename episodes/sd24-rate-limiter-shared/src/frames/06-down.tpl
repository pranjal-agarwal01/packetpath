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
          // If the store goes down, decide up front: fail open (let traffic through) or fail closed (block it).
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), mid = el("g", {}, svg), top = el("g", {}, svg);
          var n = RS.net(top, lines, "store");
          [n.cli, n.cw].forEach(function (g) { g.setAttribute("opacity", 0.4); });
          var st = RS.store(mid, "REDIS · IN MEMORY", true);
          var cnt = RS.card(top, RS.CX, RS.STY, ["COUNTER"]);
          var x = RS.cross(svg, RS.CX + 120, RS.ST.t - 6);
          RS.die(tl, st, C.down - 0.15);
          tl.fromTo([cnt, n.sw], { opacity: 1 }, { opacity: 0.35, duration: 0.35, immediateRender: false }, C.down - 0.15);
          tl.fromTo(x, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.down - 0.05);
          RS.pulse(tl, n.srv, C.decide - 0.05, 1.1);
          var open = G.pill(svg, 366, 1478, "FAIL OPEN · LET THROUGH", { align: "mid", size: 24, h: 42 });
          var shut = G.pill(svg, 745, 1478, "FAIL CLOSED · BLOCK", { align: "mid", size: 24, h: 42 });
          RS.pop(tl, open, C.through - 0.15);
          RS.pop(tl, shut, C.block - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
