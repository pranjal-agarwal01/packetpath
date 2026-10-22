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
          // Minutes 20-40: go deep on the one or two parts the interviewer cares about.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var b = IP.bar(svg, 1080, 3);
          IP.fill(tl, b, C.deep - 0.15);
          var d = IP.design(svg), B = d.b;
          [B.client, B.db, B.a1, B.a2, B.a3, B.server, B.cache].forEach(function (n) { n.setAttribute("opacity", 0.3); });
          var f1 = IP.focus(svg, "server"), f2 = IP.focus(svg, "cache");
          [[f1, B.server, C.one], [f2, B.cache, C.two]].forEach(function (p) {
            tl.fromTo(p[0], { opacity: 0 }, { opacity: 1, duration: 0.3, ease: "power2.out" }, p[2] - 0.1);
            tl.fromTo(p[1], { opacity: 0.3 }, { opacity: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, p[2] - 0.1);
          });
          var most = G.pill(svg, 540, 1462, "MOST OF YOUR TIME", { align: "mid", size: 28 });
          IP.pop(tl, most, C.most - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
