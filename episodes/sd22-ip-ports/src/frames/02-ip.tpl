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
          // The IP address finds the device, like the street address of a building.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg);
          PT.building(top);
          var plate = PT.plate(svg, "203.0.113.7");
          PT.pop(tl, plate, Math.max(0.05, C.ip - 0.15));
          var def = PT.chip(svg, 540, 1035, "IP ADDRESS → THE DEVICE", { align: "mid", size: 28, h: 50, pad: 18 });
          PT.pop(tl, def, C.device - 0.12);
          var like = PT.chip(svg, 540, 1480, "LIKE A STREET ADDRESS", { align: "mid", size: 28, h: 48, cls: "nc-o" });
          PT.pop(tl, like, C.street - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
