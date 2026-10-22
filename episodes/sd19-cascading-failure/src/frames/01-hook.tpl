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
          // Hook (and the cover): CALLER -> A -> B, B already slow; on 'fail' the slowness climbs to every card.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          var c = CF.svc(top, 230, "CALLER", 30), a = CF.svc(top, 540, "A"), b = CF.svc(top, 850, "B");
          CF.link(lines, c, a); CF.link(lines, a, b);
          CF.slowNow(b);
          var one = G.pill(svg, 540, 1080, "ONE SLOW SERVICE", { align: "mid", size: 30, h: 54 });
          tl.fromTo(one, { scale: 1, transformOrigin: "50% 50%" }, { scale: 1.08, duration: 0.15, ease: "power2.out", immediateRender: false }, C.slower);
          tl.fromTo(one, { scale: 1.08, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, C.slower + 0.15);
          // the slowness climbs back up the chain, right to left
          CF.goSlow(tl, a, C.whole - 0.1);
          CF.goSlow(tl, c, C.whole + 0.25);
          var down = G.pill(svg, 540, 1440, "WHOLE SYSTEM DOWN", { align: "mid", size: 28, outline: true });
          CF.pop(tl, down, C.fail - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
