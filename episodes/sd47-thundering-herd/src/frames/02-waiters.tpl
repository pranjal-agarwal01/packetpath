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
          // A thundering herd is many waiters woken by one event, like your server coming back after an outage.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var sleep = TH.herd(svg, 170, 1110, 4, 3, 100, 110, 0.45, true);
          var awake = TH.herd(svg, 170, 1110, 4, 3, 100, 110, 0.45, false);
          K.pop(tl, K.txt(svg, 330, 1440, "MANY WAITERS", "lab-fg mid"), C.many - 0.15);
          K.reveal(tl, awake, C.woken - 0.05, 0.4);
          var srv = K.server(svg, 800, 1180, 100, null);
          var up = G.pill(svg, 800, 1380, "BACK UP", { align: "mid", size: 30, h: 54 });
          K.pop(tl, up, C.event - 0.15);
          K.light(tl, srv, C.server - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
