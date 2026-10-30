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
          // Hook (and the cover): one lost packet. On HTTP/2 every stream stalls; on HTTP/3 only its own.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg);
          HV.say(svg, "ONE LOST PACKET");
          var h2 = HV.row(top, 1205, "HTTP/2", []);
          var h3 = HV.row(top, 1410, "HTTP/3", ["A", "C"]);
          HV.pulse(tl, h2.x, Math.max(0.05, C.lost - 0.05), 1.35);
          HV.pulse(tl, h2.lab, Math.max(0.05, C.stall - 0.05), 1.12);
          HV.pulse(tl, h3, C.not - 0.05, 1.04);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
