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
          // A WebSocket starts as a normal HTTP request, with one extra header: upgrade.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var e = WS.ends(svg, 1120);
          var a = K.arrow(svg, [320, 1120], [780, 1120]);
          K.drawArrow(tl, a, C.http - 0.15);
          var req = K.sheet(svg, 240, 1275, 600, [{ t: "GET /chat HTTP/1.1", c: "k-code-d" }, { t: "Host: example.com", c: "k-code-d" },
            { t: "Upgrade: websocket", c: "k-code" }], { lh: 48 });
          K.pop(tl, req, C.request - 0.15);
          var hl = el("rect", { x: 255, y: 1390, width: 570, height: 46, rx: 8, class: "ws-hl" }, svg);
          K.reveal(tl, hl, C.upgrade - 0.1, 0.3);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
