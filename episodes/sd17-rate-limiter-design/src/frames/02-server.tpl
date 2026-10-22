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
          // Not on the client: anyone can edit client code. The limit lives on your side.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var n = RL.net(svg, "slot");
          var lim = RL.chip(svg, RL.CLI[0], 1172, "LIMITER");
          var no = RL.cross(svg, RL.CLI[0] + 94, 1172);
          tl.fromTo(no, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.client - 0.05);
          tl.fromTo(lim, { opacity: 1 }, { opacity: 0.35, duration: 0.3, immediateRender: false }, C.edit);
          // your side: everything from the middle to the servers
          var side = el("g", {}, svg);
          el("rect", { x: 405, y: 1062, width: 560, height: 418, rx: 18, class: "side" }, side);
          RL.chip(side, 520, 1440, "YOUR SIDE", { size: 26, h: 44 });
          tl.fromTo(side, { opacity: 0 }, { opacity: 1, duration: 0.4, ease: "power2.out" }, C.side - 0.25);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
