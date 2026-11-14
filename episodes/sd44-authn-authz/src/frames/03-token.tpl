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
          // The server checks that proof, then gives you a session or a token that says it's you.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), mv = el("g", {}, svg);
          K.person(top, 220, 1130, 0.9);
          var srv = K.server(top, 830, 1110, 110, "SERVER");
          var go = K.arrow(lines, [300, 1110], [730, 1110]);
          K.drawArrow(tl, go, C.checks - 0.3, 0.4);
          K.txt(svg, 515, 1090, "PROOF", "lab mid sm");
          K.light(tl, srv, C.proof);
          K.popIn(tl, K.check(svg, 900, 1050, 22), C.proof + 0.1);
          var bd = AU.badge(svg, 540, 1380, "SESSION / TOKEN");
          K.pop(tl, bd, C.gives - 0.1);
          K.punch(tl, bd, C.says - 0.05, 1.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
