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
          // Open the short link: look up the code, redirect to the long one.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          US.arrow(lines, [404, 1262], [712, 1262], "ln-dim");
          US.arrow(lines, [716, 1330], [408, 1330], "ln-dim");
          var bw = US.browser(top, 250, 1290, 300, 190, "sho.rt/" + US.CODE);
          US.txt(top, 250, 1432, "BROWSER", "lab-fg", { mid: true });
          var to = US.txt(bw, 250, 1316, "example.com/…", "mono-fg", { size: 24, mid: true });
          to.setAttribute("opacity", 0);
          var sv = US.service(top, 790, 1346, "SHORTENER");
          var rd = G.pill(svg, 540, 1100, "REDIRECT → LONG URL", { align: "mid", size: 28 });
          US.pop(tl, bw, C.opens - 0.3);
          US.travel(tl, req, [404, 1262], [[[716, 1262], 0.4]], C.short - 0.1);
          US.pulse(tl, sv, C.look, 1.08);
          US.pop(tl, rd, C.redirect - 0.1);
          var back = US.travel(tl, req, [716, 1330], [[[404, 1330], 0.4]], C.redirect);
          tl.fromTo(bw.t, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, Math.max(back, C.long - 0.1));
          tl.fromTo(to, { opacity: 0 }, { opacity: 1, duration: 0.25, immediateRender: false }, Math.max(back, C.long - 0.1) + 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
