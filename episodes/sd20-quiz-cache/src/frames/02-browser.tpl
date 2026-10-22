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
          // First the browser checks its own cache; a fresh copy means nothing leaves your device.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg);
          QC.browser(top, 540, 1240, "YOUR BROWSER", 380, 250);
          var cache = el("g", {}, top);
          el("rect", { x: 430, y: 1226, width: 220, height: 64, rx: 8, class: "card" }, cache);
          el("text", { x: 540, y: 1268, class: "lab-fg mid" }, cache).textContent = "CACHE";
          tl.fromTo(cache, { opacity: 0 }, { opacity: 1, duration: 0.3 }, C.cache - 0.15);
          var fresh = G.pill(svg, 520, 1060, "FRESH?", { align: "mid", size: 30, h: 54 });
          QC.pop(tl, fresh, C.fresh - 0.1);
          var ok = QC.check(svg, 616, 1060);
          QC.popIn(tl, ok, C.then - 0.1);
          var none = G.pill(svg, 540, 1460, "NOTHING LEAVES YOUR DEVICE", { align: "mid", size: 28, outline: true });
          QC.pop(tl, none, C.nothing - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
