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
          // Netflix runs its own delivery network, Open Connect, with servers inside internet providers.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg);
          NF.building(top, 170, 1040, 910, 1410, "YOUR INTERNET PROVIDER");
          var oc = G.pill(svg, 540, 1462, "NETFLIX OPEN CONNECT", { align: "mid", size: 28 });
          NF.pop(tl, oc, C.open - 0.05);
          var b1 = NF.box(top, 410, 1300, 84, "BOX"), b2 = NF.box(top, 670, 1300, 84, "BOX");
          [b1, b2].forEach(function (b, k) {
            tl.fromTo(b, { opacity: 0, y: -20 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, C.servers - 0.15 + k * 0.18);
          });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
