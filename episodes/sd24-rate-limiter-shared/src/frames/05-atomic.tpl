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
          // Each request adds one to the user's key in one atomic step, so no two servers miscount.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), mid = el("g", {}, svg), top = el("g", {}, svg), fly = el("g", {}, svg);
          var n = RS.net(top, lines, "store");
          [n.cli, n.cw].forEach(function (g) { g.setAttribute("opacity", 0.4); });
          RS.store(mid, "REDIS · IN MEMORY");
          var kv = RS.kv(top, "user:42 · 10:31", ["57", "58", "59", "60", "61"]);
          RS.note(svg, RS.CX, 1332, "mid");
          // one request on each server: each adds one, one after the other
          var a = C.adds - 0.15;
          RS.tick(tl, kv, 0, RS.plus(tl, fly, 0, a, 0.5));
          RS.tick(tl, kv, 1, RS.plus(tl, fly, 1, a + 0.6, 0.5));
          RS.pulse(tl, kv.key, C.key - 0.1, 1.08);
          // (the step tag already reads ONE ATOMIC STEP; the pill names it: Redis INCR reads and adds in one go)
          var at = G.pill(svg, 540, 1040, "INCR: READ + ADD AT ONCE", { align: "mid", size: 30, h: 54 });
          RS.pop(tl, at, C.atomic - 0.15);
          // both servers at once: both ones still count
          var b = C.servers - 0.45;
          RS.plus(tl, fly, 0, b, 0.5);
          RS.plus(tl, fly, 1, b, 0.5);
          RS.tick(tl, kv, 2, b + 0.5);
          RS.tick(tl, kv, 3, b + 0.66, true);
          var ok = G.pill(svg, 540, 1478, "NO MISCOUNT", { align: "mid", size: 28, outline: true });
          RS.pop(tl, ok, C.miscount - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
