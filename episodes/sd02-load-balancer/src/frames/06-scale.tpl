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
          // One picture: two more servers join behind the balancer. The users' side never changes.
          var C = CUES;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var r = LBS.scene(svg, { xs: LBS.SX5 });
          var added = [0, 4];
          added.forEach(function (k, i) {
            r.fan[k].setAttribute("opacity", 0);
            tl.fromTo(r.srv[k].g, { opacity: 0, y: 22 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, C.add + i * 0.12);
            tl.fromTo(r.fan[k], { opacity: 0 }, { opacity: 1, duration: 0.35, immediateRender: false }, C.add + 0.2 + i * 0.12);
          });

          // same address: a request still goes app.com -> balancer, now to a new server
          var same = G.pill(svg, 800, LBS.ROW_Y, "SAME ADDRESS", { align: "mid", size: 26, outline: true });
          tl.fromTo(same, { opacity: 0, x: -12 }, { opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }, C.notice - 0.1);
          LBS.send(tl, r, r.srv[4], C.users - 0.15);

          var tag = G.pill(svg, 540, 1488, "HORIZONTAL SCALING", { align: "mid", size: 30 });
          tl.fromTo(tag, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, C.horizontal - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
