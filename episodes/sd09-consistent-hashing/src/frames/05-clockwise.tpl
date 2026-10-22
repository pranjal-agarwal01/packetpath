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
          // Each key walks clockwise to the first server it meets: that's its home.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg), trail = el("g", {}, svg), mv = el("g", {}, svg);
          CH.ring(top);
          var KEYS = [50, 80, 130, 160, 190, 235, 250, 320, 345], SRV = [[30, "S0"], [110, "S1"], [220, "S2"], [300, "S3"]];
          SRV.forEach(function (s) { CH.node(top, s[0], s[1]); });
          KEYS.forEach(function (a) { if (a !== 130) CH.rdot(top, a); });
          var path = el("path", { d: CH.arc(130, 210), class: "trail" }, trail);
          var k = CH.rdot(mv, 130, "kdot-on");
          var S = { a: 130 };
          function place() { var p = CH.pt(S.a); k.setAttribute("cx", p[0].toFixed(1)); k.setAttribute("cy", p[1].toFixed(1)); }
          G.draw(tl, path, C.clockwise - 0.1, 1.1, "power1.inOut");
          tl.fromTo(S, { a: 130 }, { a: 210, duration: 1.1, ease: "power1.inOut", onUpdate: place, immediateRender: false }, C.clockwise - 0.1);
          var home = G.pill(svg, 540, 1478, "THAT'S ITS HOME: S2", { align: "mid", size: 28 });
          CH.pop(tl, home, C.home - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
