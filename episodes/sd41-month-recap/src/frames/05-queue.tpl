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
          // Four: a queue lets one service hand off work and move on, instead of waiting.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var a = K.card(svg, 190, 1180, 200, 100, "SERVICE A", { lit: true, size: 26 });
          var q = RC.tube(svg, 330, 750, 1180, 5);
          var b = K.card(svg, 890, 1180, 200, 100, "SERVICE B", { size: 26 });
          K.txt(svg, 540, 1270, "QUEUE", "lab-fg mid");
          K.pop(tl, q, C.queue - 0.15);
          q.boxes.forEach(function (bx, i) { K.fade(tl, bx, C.hand - 0.1 + i * 0.12, 0.15, 1, 0.25); });
          var mv = el("g", {}, svg);
          K.check(mv, 140, 1400, 22);
          K.txt(mv, 180, 1410, "A MOVES ON", "lab-fg");
          K.pop(tl, mv, C.move - 0.15);
          var nw = el("g", {}, svg);
          K.cross(nw, 640, 1400, 22);
          K.txt(nw, 680, 1410, "NO WAITING", "lab-fg");
          K.pop(tl, nw, C.waiting - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
