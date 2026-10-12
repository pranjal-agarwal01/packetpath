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
          // One picture: the load balancer drops in, meets a request, and picks a server for it.
          var C = CUES;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var r = LBS.scene(svg);
          var base = [r.users.g, r.uline, r.addr].concat(r.srv.map(function (s) { return s.g; }));
          tl.fromTo(base, { opacity: 0 }, { opacity: 1, duration: 0.4 }, 0.08);

          tl.fromTo(r.lb.g, { opacity: 0, y: -26 }, { opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }, C.balancer - 0.25);
          G.draw(tl, r.hubLine, C.balancer - 0.05, 0.35);
          r.fan.forEach(function (l, i) { G.draw(tl, l, C.balancer + 0.15 + i * 0.08, 0.4); });

          // it meets the request first, then picks a server
          LBS.send(tl, r, r.srv[1], C.meets - 0.05, Math.max(0.2, C.picks - C.meets - 0.2));
          var pick = r.srv[1];
          tl.fromTo(pick.hi, { opacity: 0 }, { opacity: 1, duration: 0.2, immediateRender: false }, C.picks + 0.25);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
