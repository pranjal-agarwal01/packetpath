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
          // Hook (and the cover): never encrypt passwords, hash them.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg);
          HE.data(top, 210, 1080, "pa55word");
          K.lock(top, 540, 1080, 1);
          K.key(top, 540, 1150, 0.8);
          HE.data(top, 870, 1080, "x9#Lq…", false);
          K.cross(top, 960, 1030, 20);
          K.txt(top, 540, 1220, "ENCRYPT: KEY BRINGS IT BACK", "lab mid sm");
          var bot = el("g", {}, svg);
          HE.data(bot, 210, 1340, "pa55word");
          K.arrow(bot, [340, 1340], [700, 1340]);
          HE.print(bot, 830, 1340, null);
          K.check(bot, 920, 1280, 20);
          K.txt(bot, 540, 1462, "HASH: NO WAY BACK", "lab-fg mid");
          K.punch(tl, top, C.encrypt - 0.05, 1.03);
          K.punch(tl, bot, C.hash - 0.05, 1.04);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
