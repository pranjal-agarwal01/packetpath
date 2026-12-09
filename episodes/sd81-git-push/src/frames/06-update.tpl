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
          // Then the server moves its branch to your commit, if yours builds on its latest.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var c = GP.commits(svg, 180, 1220, 5, 180, 3);
          var t = GP.tag(svg, 540, 1120);
          K.pop(tl, t, C.branch - 0.15);
          tl.fromTo(t, { x: 0 }, { x: 360, duration: 0.6, ease: "power2.inOut", immediateRender: false }, K.at(C.commit - 0.2));
          K.reveal(tl, K.txt(svg, 810, 1300, "YOURS", "lab-fg mid sm"), C.commit);
          K.reveal(tl, K.txt(svg, 360, 1300, "ALREADY THERE", "lab mid sm"), C.commit);
          var ok = el("g", {}, svg);
          K.check(ok, 230, 1420, 22);
          K.txt(ok, 275, 1430, "BUILDS ON ITS LATEST", "lab-fg");
          K.txt(ok, 275, 1480, "IF NOT: REJECTED", "lab sm");
          K.pop(tl, ok, C.builds - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
