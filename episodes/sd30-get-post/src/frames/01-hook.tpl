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
          // Hook (and the cover): a delete link that uses GET, and a crawler that follows every link.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var page = el("g", {}, svg);
          K.card(page, 330, 1180, 400, 280, null, { lit: true });
          K.txt(page, 330, 1100, "YOUR SITE", "lab mid sm");
          var btn = GP.button(page, 330, 1180, "DELETE", "GET /posts/7/delete");
          var bot = K.server(svg, 820, 1160, 90, "CRAWLER");
          var a = K.arrow(svg, [740, 1180], [560, 1180]);
          var wipe = G.pill(svg, 540, 1450, "IT FOLLOWS EVERY LINK", { align: "mid", size: 30, h: 54 });
          K.punch(tl, btn, C.link - 0.05, 1.06);
          K.punch(tl, bot, C.crawler - 0.05, 1.06);
          K.punch(tl, wipe, C.wipe - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
