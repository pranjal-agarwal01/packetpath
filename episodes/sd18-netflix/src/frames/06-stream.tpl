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
          // The video streams from that box, and quality shifts up or down with your connection.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          NF.seg(lines, [586, 1362], [372, 1352], "ln-fg");
          NF.tv(top, 250, 1350, "YOUR TV");
          NF.box(top, 660, 1400, 76, "BOX 2");
          NF.stream(tl, req, [586, 1362], [380, 1352], 5, C.streams - 0.2, C.dur - C.streams + 0.2, 0.55, false);
          var hd = G.pill(svg, 470, 1200, "QUALITY: HD", { align: "mid", size: 28 });
          var sd = G.pill(svg, 470, 1200, "QUALITY: SD", { align: "mid", size: 28, outline: true });
          sd.setAttribute("opacity", 0);
          // HD and SD swap in place: intentional overlap
          [hd, sd].forEach(function (g) { g.querySelector("text").setAttribute("data-layout-allow-overlap", ""); });
          NF.pop(tl, hd, C.quality - 0.1);
          tl.fromTo(hd, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, C.down - 0.05);
          tl.fromTo(sd, { opacity: 0 }, { opacity: 1, duration: 0.2, immediateRender: false }, C.down - 0.05);
          tl.fromTo(sd, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, C.connection + 0.1);
          tl.fromTo(hd, { opacity: 0 }, { opacity: 1, duration: 0.2, immediateRender: false }, C.connection + 0.1);
          var ad = el("text", { x: 470, y: 1140, class: "lab mid" }, svg);
          ad.textContent = "FOLLOWS YOUR CONNECTION";
          NF.pop(tl, ad, C.up - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
