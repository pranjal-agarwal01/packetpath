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
          // With a session, the server keeps your login. Your cookie holds only a random ID.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var srv = K.server(svg, 780, 1090, 80, null);
          var st = K.db(svg, 780, 1220, 90, 90, "SESSION STORE", true);
          K.pop(tl, st, C.keeps - 0.15);
          K.browser(svg, 270, 1180, 230, 160, "YOUR BROWSER");
          var ck = G.pill(svg, 270, 1200, "ID 7f3a9c", { align: "mid", size: 26, h: 46, outline: true });
          K.pop(tl, ck, C.cookie - 0.15);
          K.pop(tl, K.txt(svg, 270, 1420, "ONLY A RANDOM ID", "lab mid"), C.random - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
