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
          // Your mail app hands it to your provider's outgoing server, using a protocol called SMTP.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), mv = el("g", {}, svg);
          K.seg(lines, [330, 1180], [760, 1180], "ln-dim");
          K.laptop(top, 230, 1170, "MAIL APP");
          var out = K.server(top, 850, 1150, 96, "OUTGOING");
          K.txt(top, 850, 1300, "YOUR PROVIDER", "lab mid sm");
          K.travel(tl, EM.letter(mv), [330, 1170], [760, 1170], C.hands - 0.1, 0.8);
          K.light(tl, out, C.outgoing - 0.1);
          K.pop(tl, EM.proto(svg, 540, 1420, "SMTP"), C.smtp - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
