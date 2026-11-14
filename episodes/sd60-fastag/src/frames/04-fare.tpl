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
          // The plaza sends the read to its bank, the acquirer, which looks up your vehicle class and works out the fare.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          K.server(top, 200, 1060, 90, "PLAZA");
          var acq = FT.bank(top, 540, 1090, "ACQUIRER BANK", true);
          K.pop(tl, acq, C.bank - 0.15);
          var a1 = K.arrow(lines, [270, 1090], [440, 1090]);
          K.drawArrow(tl, a1, C.sends - 0.2, 0.35);
          var m = K.sheet(svg, 680, 1010, 300, [{ t: "MAPPER", c: "lab-fg" }, { t: "CLASS: CAR", c: "k-code" }], { lh: 50 });
          K.pop(tl, m, C.vehicle - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1380, "FARE BY VEHICLE CLASS", { align: "mid", size: 30, h: 54 }), C.fare - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
