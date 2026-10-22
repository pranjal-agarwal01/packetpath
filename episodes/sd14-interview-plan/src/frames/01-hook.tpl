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
          // Hook (and the cover): a 45-minute clock and the bar, with the first five minutes outlined.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg);
          var clock = el("text", { x: 540, y: 1205, class: "clock" }, top);
          clock.textContent = "45:00";
          var b = IP.bar(top, 1275, -1, { bare: true });
          var hl = IP.outline(top, 1275, 0);
          var warn = G.pill(svg, 540, 1440, "DON'T WASTE THE FIRST 5", { align: "mid", size: 30, h: 54 });
          IP.pulse(tl, clock, C.fortyfive - 0.05, 1.06);
          tl.fromTo(hl, { opacity: 0.55 }, { opacity: 1, duration: 0.25, immediateRender: false }, C.waste - 0.1);
          IP.pulse(tl, warn, C.waste - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
