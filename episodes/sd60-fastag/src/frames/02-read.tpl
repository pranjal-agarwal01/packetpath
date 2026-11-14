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
          // A passive RFID tag sits on your windshield. The lane's reader picks up its tag ID as you roll in.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var gt = FT.gantry(svg, 230, 850, 1010);
          var c = FT.car(svg, 400, 1210, 1.1);
          K.punch(tl, c.tag, C.windshield - 0.05, 1.8);
          K.reveal(tl, K.txt(svg, 470, 1335, "PASSIVE RFID TAG", "lab-fg mid sm"), C.passive - 0.1);
          var waves = el("g", {}, svg);
          [30, 55, 80].forEach(function (r) { el("path", { d: "M" + (540 - r) + " " + (1050 + r * 0.6) + "Q540 " + (1050 + r * 1.3) + " " + (540 + r) + " " + (1050 + r * 0.6), class: "ln-fg" }, waves); });
          K.reveal(tl, waves, C.reader - 0.1);
          tl.fromTo(c, { x: 0 }, { x: 140, duration: 1.4, ease: "power1.out", immediateRender: false }, K.at(C.roll - 0.4));
          K.pop(tl, G.pill(svg, 540, 1420, "TAG ID  34161F…", { align: "mid", size: 28, h: 52 }), C.id - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
