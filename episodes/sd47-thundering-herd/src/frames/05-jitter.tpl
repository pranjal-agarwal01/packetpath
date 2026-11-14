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
          // Fix one: jitter. Each client waits a random delay first, so the arrivals spread out.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var ax = el("g", {}, svg);
          el("path", { d: "M170 1330H910", class: "ln-fg" }, ax);
          G.arrowHead(ax, 910, 1330, 0, "ln-fg");
          K.txt(ax, 880, 1380, "TIME", "lab mid sm");
          K.txt(ax, 250, 1380, "BACK UP", "lab mid sm");
          K.pop(tl, G.pill(svg, 540, 1060, "JITTER: A RANDOM DELAY EACH", { align: "mid", size: 26, h: 48 }), C.jitter - 0.15);
          var xs = [300, 470, 360, 760, 560, 840, 650, 420];
          xs.forEach(function (x, i) {
            var d = el("circle", { cx: 250, cy: 1300 - i * 22, r: 11, class: "fg" }, svg);
            tl.fromTo(d, { attr: { cx: 250, cy: 1300 - i * 22 } }, { attr: { cx: x, cy: 1300 }, duration: 0.7, ease: "power2.inOut", immediateRender: false }, K.at(C.random - 0.1 + i * 0.06));
          });
          K.pop(tl, K.txt(svg, 540, 1460, "ARRIVALS SPREAD OUT", "lab-fg mid"), C.spread - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
