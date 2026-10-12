<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .num { font: 600 30px "Geist Mono", monospace; fill: #f2f2f0; text-anchor: middle; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg></div>
      </div>
      <script>
        /*__LIB__*/
        /*__SCENE__*/
        /*__CUES__*/
        (function () {
          // One picture: round robin. Each spoken number sends one request to the next server.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var r = LBS.scene(svg);
          var tag = G.pill(svg, 815, 1199, "ROUND ROBIN", { align: "mid", size: 28 });
          tl.fromTo(tag, { opacity: 0, x: 14 }, { opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }, C.robin - 0.05);

          // the turn number under each server as its request lands
          var nums = r.srv.map(function (s, i) {
            var t = el("text", { x: s.x, y: 1482, class: "num", opacity: 0 }, svg);
            t.textContent = String(i + 1);
            return t;
          });
          var turns = [[C.one, 0], [C.two, 1], [C.three, 2], [C.one2, 0]];
          turns.forEach(function (tn, k) {
            var t = tn[0] - 0.42, s = r.srv[tn[1]];
            LBS.send(tl, r, s, t);
            if (k < 3) tl.fromTo(nums[tn[1]], { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }, t + 0.5);
            else tl.fromTo(nums[0], { scale: 1.5, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.35, ease: "power2.out", immediateRender: false }, t + 0.5);
          });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
