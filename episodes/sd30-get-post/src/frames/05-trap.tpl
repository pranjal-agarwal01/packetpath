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
          // So a delete button built as a GET link? Any crawler that finds it can press it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var btn = GP.button(svg, 300, 1150, "DELETE", "GET /posts/7/delete");
          K.punch(tl, btn, C.get - 0.05, 1.06);
          var bot = el("g", {}, svg);
          K.server(bot, 820, 1140, 90, "CRAWLER");
          var a = K.arrow(svg, [740, 1150], [450, 1150]);
          K.pop(tl, bot, C.crawler - 0.15);
          K.drawArrow(tl, a, C.finds - 0.1, 0.4);
          var gone = el("g", {}, svg);
          K.cross(gone, 300, 1340, 24);
          K.txt(gone, 300, 1410, "POST 7 DELETED", "lab-fg mid");
          K.popIn(tl, gone, C.press - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
