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
          // With a webhook, you register one URL of yours with the provider, just once.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg);
          WH.ends(top);
          var u = K.sheet(svg, 150, 1260, 780, [{ t: "WEBHOOK URL", c: "lab-fg" }, { t: "https://you.app/hooks/pay", c: "k-code" }], { lh: 50 });
          K.pop(tl, u, C.register - 0.15);
          var ar = K.arrow(svg, [540, 1250], [770, 1125]);
          K.drawArrow(tl, ar, C.provider - 0.2, 0.4);
          K.popIn(tl, G.pill(svg, 540, 1470, "REGISTERED ONCE", { align: "mid", size: 26, h: 46 }), C.once - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
