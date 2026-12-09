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
          // The token works once, and expires after a short time.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var r1 = el("g", {}, svg);
          el("rect", { x: 160, y: 1012, width: 760, height: 96, rx: 14, class: "card-fg" }, r1);
          K.txt(r1, 200, 1070, "1ST USE", "lab-fg");
          K.check(r1, 860, 1060, 22);
          K.pop(tl, r1, C.works - 0.15);
          var r2 = el("g", {}, svg);
          el("rect", { x: 160, y: 1142, width: 760, height: 96, rx: 14, class: "card" }, r2);
          K.txt(r2, 200, 1200, "2ND USE", "lab");
          K.cross(r2, 860, 1190, 22);
          K.pop(tl, r2, C.once - 0.12);
          var ex = el("g", {}, svg);
          K.txt(ex, 160, 1330, "EXPIRES", "lab-fg");
          var m = K.meter(ex, 420, 1320, 500, 1);
          K.pop(tl, ex, C.expires - 0.15);
          tl.fromTo(m.fill, { attr: { d: "M420 1320H920" } }, { attr: { d: "M420 1320H426" }, duration: 1.4, ease: "power1.in", immediateRender: false }, K.at(C.short - 0.1));

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
