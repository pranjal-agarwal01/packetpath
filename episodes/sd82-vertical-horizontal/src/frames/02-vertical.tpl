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
          // Vertical: a bigger machine, more CPU and memory. No code changes.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var s = el("g", {}, svg);
          K.server(s, 380, 1110, 170);
          tl.fromTo(s, { scale: 0.55, svgOrigin: "380 1300" }, { scale: 1, svgOrigin: "380 1300", duration: 0.7, ease: "power2.out" }, K.at(C.bigger - 0.2));
          var specs = el("g", {}, svg);
          K.txt(specs, 640, 1150, "+ CPU", "k-code");
          K.reveal(tl, specs, C.cpu - 0.15);
          var mem = K.txt(svg, 640, 1230, "+ MEMORY", "k-code");
          K.reveal(tl, mem, C.memory - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1440, "NO CODE CHANGES", { align: "mid", size: 30, h: 54 }), C.code - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
