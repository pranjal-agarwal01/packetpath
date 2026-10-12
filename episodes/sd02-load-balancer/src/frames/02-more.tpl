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
          // One picture: three servers now, but users still only know one address. Which one?
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var r = LBS.scene(svg, { lb: false });
          var mid = r.srv[1], sides = [r.srv[0].g, r.srv[2].g];
          r.fan.forEach(function (l) { l.setAttribute("opacity", 0); });
          var ask = r.srv.map(function (s) { return LBS.seg(r.lines, [540, 1034], s.c, "dash"); });

          tl.fromTo(mid.g, { opacity: 0 }, { opacity: 1, duration: 0.4 }, 0.1);
          tl.fromTo(sides, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out", stagger: 0.12 }, C.add);
          tl.fromTo([r.users.g, r.uline], { opacity: 0 }, { opacity: 1, duration: 0.4, ease: "power2.out" }, C.users - 0.1);
          tl.fromTo(r.addr, { opacity: 0, scale: 0.8, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.one - 0.05);

          // "which one?"
          ask.forEach(function (l, i) { G.draw(tl, l, C.address + 0.1 + i * 0.08, 0.4); });
          var q = G.bubble(svg, 540, 1215, "which one?", { align: "mid", tail: "mid", size: 30 });
          tl.fromTo(q, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, C.address_e);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
