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
          // Your phone encrypts the message so only your friend's phone can read it. Not even WhatsApp.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg);
          var P = [540, 1250];
          el("rect", { x: P[0] - 110, y: P[1] - 150, width: 220, height: 300, rx: 24, class: "ph" }, top);
          el("path", { d: "M" + (P[0] - 18) + " " + (P[1] - 132) + "H" + (P[0] + 18), class: "ph-l" }, top);
          var b = WA.bubble(top, P[0], P[1]);
          var e = WA.envelope(top, 1.5);
          e.setAttribute("transform", "translate(" + P[0] + " " + P[1] + ")");
          tl.fromTo(b, { opacity: 1, scale: 1, transformOrigin: "50% 50%" }, { opacity: 0, scale: 0.7, duration: 0.3, immediateRender: false }, C.encrypts - 0.05);
          tl.fromTo(e, { opacity: 0 }, { opacity: 1, duration: 0.3 }, C.encrypts + 0.1);
          var only = G.pill(svg, 540, 1060, "ONLY THEIR PHONE CAN READ IT", { align: "mid", size: 26 });
          WA.pop(tl, only, C.only - 0.1);
          var not = G.pill(svg, 540, 1462, "NOT EVEN WHATSAPP", { align: "mid", size: 28, outline: true });
          WA.pop(tl, not, C.not - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
