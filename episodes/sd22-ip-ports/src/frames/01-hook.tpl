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
          // Hook (and the cover): one laptop, one IP, three apps. How does each app get its own data?
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", { transform: "translate(540 1243) scale(1.12) translate(-540 -1243)" }, svg);
          var lap = PT.laptop(top, 370, 1115);
          var ask = PT.chip(svg, 540, 1035, "ONE IP · MANY APPS", { align: "mid", size: 30, h: 54, pad: 18 });
          var ip = PT.chip(svg, 540, 1445, "IP 192.0.2.10", { align: "mid", size: 28, h: 48, cls: "nc-o" });
          PT.pulse(tl, ip, C.one - 0.05, 1.1);
          PT.pulse(tl, lap.tiles[0], C.browser - 0.05, 1.06);
          PT.pulse(tl, lap.tiles[1], C.spotify - 0.05, 1.06);
          PT.pulse(tl, lap.tiles[2], C.whatsapp - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
