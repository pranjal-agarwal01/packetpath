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
          // But 'what's my rank?' means counting everyone above you, on every single request.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var ask = G.bubble(svg, 150, 1060, "WHAT'S MY RANK?", { size: 28 });
          K.pop(tl, ask, C.whats - 0.15);
          var col = el("g", {}, svg);
          for (var i = 0; i < 6; i++) el("rect", { x: 180, y: 1130 + i * 46, width: 330, height: 34, rx: 6, class: "card" }, col);
          el("rect", { x: 180, y: 1130 + 6 * 46, width: 330, height: 34, rx: 6, class: "card-fg" }, col);
          K.txt(col, 345, 1130 + 6 * 46 + 25, "YOU", "lab-fg mid sm");
          var n = el("g", {}, svg);
          K.txt(n, 760, 1260, "COUNT(*)", "k-code mid");
          K.txt(n, 760, 1310, "WHERE score > yours", "k-code-d mid", 26);
          K.pop(tl, n, C.counting - 0.15);
          var sweep = el("rect", { x: 172, y: 1124, width: 346, height: 46, rx: 8, class: "lb-sweep" }, svg);
          tl.fromTo(sweep, { opacity: 0, y: 0 }, { opacity: 1, duration: 0.05 }, K.at(C.counting));
          tl.fromTo(sweep, { y: 0 }, { y: 5 * 46, duration: 1.0, ease: "none", immediateRender: false }, K.at(C.counting));
          tl.fromTo(sweep, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, K.at(C.counting + 1.0));
          K.pop(tl, G.pill(svg, 760, 1420, "ON EVERY REQUEST", { align: "mid", size: 26, h: 46 }), C.every - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
