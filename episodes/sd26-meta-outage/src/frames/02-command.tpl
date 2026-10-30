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
          // Routine maintenance; a command goes out to check the backbone's capacity (paraphrased).
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var bb = MO.backbone(svg, false);
          var maint = G.pill(svg, 540, 1020, "ROUTINE MAINTENANCE", { align: "mid", size: 28, outline: true });
          MO.pop(tl, maint, Math.max(0.05, C.maintenance - 0.1));
          var t = MO.term(svg, 180, 1080, 720, 110, "check backbone capacity", "(PARAPHRASED)");
          MO.pop(tl, t, C.command - 0.12);
          // the command's target: the backbone links light up
          bb.links.forEach(function (l, k) { MO.fade(tl, l.on, C.backbone - 0.1 + k * 0.08, 0, 1); });
          tl.fromTo(bb.lab, { fill: "#8c8c8a" }, { fill: "#f2f2f0", duration: 0.3, immediateRender: false }, C.backbone - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
