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
          // The server looks up the ID and finds you. Log out, and it deletes the session.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var st = K.sheet(svg, 190, 1040, 700, [{ t: "SESSIONS · ON THE SERVER", c: "lab-fg" },
            { t: "ID 7f3a9c2e  →  user 4821", c: "k-code" }], { lh: 56 });
          var hit = el("rect", { x: 205, y: 1114, width: 670, height: 48, rx: 8, class: "ck-hit", opacity: 0 }, svg);
          K.fade(tl, hit, C.looks - 0.05, 0, 1, 0.3);
          var ok = el("g", {}, svg);
          K.check(ok, 330, 1260, 22);
          K.txt(ok, 370, 1270, "FOUND YOU: USER 4821", "lab-fg");
          K.pop(tl, ok, C.finds - 0.15);
          K.pop(tl, G.pill(svg, 540, 1380, "LOG OUT", { align: "mid", size: 28, h: 50, outline: true }), C.log - 0.1);
          K.strike(tl, svg, 220, 860, 1138, C.deletes - 0.05);
          K.fade(tl, ok, C.deletes, 1, 0.25, 0.3);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
