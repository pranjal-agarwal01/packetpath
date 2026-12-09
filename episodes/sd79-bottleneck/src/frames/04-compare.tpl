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
          // Compare each with what one machine can handle.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.txt(svg, 540, 1040, "LOAD VS ONE MACHINE", "lab-fg mid");
          var rows = [["LB", 0.25], ["APP", 0.45], ["DATABASE", 1.0]];
          rows.forEach(function (r, k) {
            var y = 1140 + k * 100;
            K.txt(svg, 150, y + 10, r[0], "lab-fg");
            var m = K.meter(svg, 430, y, 460, 0.01);
            tl.fromTo(m.fill, { attr: { d: "M430 " + y + "H434" } }, { attr: { d: "M430 " + y + "H" + (430 + 460 * r[1]).toFixed(0) },
              duration: 0.7, ease: "power2.out", immediateRender: false }, K.at(C.compare - 0.1 + k * 0.15));
          });
          var lim = el("g", {}, svg);
          el("path", { d: "M890 1100V1360", class: "dash" }, lim);
          K.txt(lim, 900, 1410, "ONE MACHINE'S LIMIT", "lab end sm");
          K.reveal(tl, lim, C.machine - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
