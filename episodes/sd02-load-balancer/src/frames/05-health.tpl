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
          // One picture: health checks. Every server answers, one dies, traffic skips it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var r = LBS.scene(svg), H = LBS.HUB;

          // a ping to every server, and a tick back from each
          var oks = r.srv.map(function (s) { return LBS.check(svg, s.x, 1470); });
          r.srv.forEach(function (s, i) {
            var ping = el("circle", { r: 9, cx: H[0], cy: H[1], class: "ping", opacity: 0 }, svg);
            tl.fromTo(ping, { attr: { cx: H[0], cy: H[1] }, opacity: 0 }, { opacity: 1, duration: 0.08 }, C.health);
            tl.fromTo(ping, { attr: { cx: H[0], cy: H[1] } }, { attr: { cx: s.c[0], cy: s.c[1] }, duration: 0.4, ease: "power1.inOut", immediateRender: false }, C.health);
            tl.fromTo(ping, { opacity: 1 }, { opacity: 0, duration: 0.12, immediateRender: false }, C.health + 0.38);
            tl.fromTo(oks[i], { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }, C.checks + i * 0.1);
          });

          // one dies
          var bad = r.srv[1], x = LBS.cross(svg, bad.x, 1470);
          tl.fromTo(bad.base, { opacity: 1 }, { opacity: 0, duration: 0.3, immediateRender: false }, C.dies);
          tl.fromTo(bad.dead, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.dies);
          tl.fromTo(oks[1], { opacity: 1 }, { opacity: 0, duration: 0.15, immediateRender: false }, C.dies);
          tl.fromTo(x, { opacity: 0 }, { opacity: 1, duration: 0.25 }, C.dies + 0.05);
          tl.fromTo(r.fan[1], { opacity: 1 }, { opacity: 0.15, duration: 0.3, immediateRender: false }, C.dies + 0.1);

          // traffic keeps flowing, around it
          LBS.send(tl, r, r.srv[0], C.stops - 0.3);
          LBS.send(tl, r, r.srv[2], C.traffic - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
