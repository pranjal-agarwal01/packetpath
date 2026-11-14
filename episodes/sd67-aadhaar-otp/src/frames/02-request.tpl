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
          // One: the app sends your Aadhaar number to UIDAI, through a licensed agency's secure link.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), mv = el("g", {}, svg);
          K.seg(lines, [250, 1170], [410, 1170], "ln");
          K.seg(lines, [630, 1170], [730, 1170], "ln-fg");
          K.server(svg, 180, 1140, 70, "THE APP");
          var asa = K.card(svg, 520, 1170, 220, 96, null, { lit: false });
          K.txt(asa, 520, 1162, "LICENSED", "lab-fg mid sm");
          K.txt(asa, 520, 1194, "AGENCY", "lab-fg mid sm");
          AO.uidai(svg, 850, 1170);
          K.travel(tl, K.packet(mv), [250, 1140], [410, 1140], C.sends - 0.1, 0.5);
          K.travel(tl, K.packet(mv), [630, 1140], [740, 1140], C.uidai - 0.05, 0.4);
          K.pop(tl, G.pill(svg, 330, 1330, "AADHAAR NUMBER", { align: "mid", size: 26, h: 46 }), C.number - 0.15);
          K.pop(tl, K.lock(svg, 680, 1330, 0.6), C.secure - 0.1);
          K.pop(tl, K.txt(svg, 680, 1400, "SECURE LINK", "lab-fg mid sm"), C.link - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
