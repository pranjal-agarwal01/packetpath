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
          // The receiving server checks it for spam and fakes, then files it in the right mailbox.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.server(svg, 200, 1130, 84, "RECEIVER");
          K.envelope(svg, 420, 1120, 110, true);
          var chk = el("g", {}, svg);
          K.check(chk, 610, 1080, 18);
          K.txt(chk, 645, 1090, "SPAM?", "lab-fg");
          var fk = el("g", {}, svg);
          K.check(fk, 610, 1160, 18);
          K.txt(fk, 645, 1170, "FAKE?", "lab-fg");
          K.pop(tl, chk, C.spam - 0.15);
          K.pop(tl, fk, C.fakes - 0.15);
          var box = el("g", {}, svg);
          K.card(box, 540, 1360, 420, 120, null, { lit: true });
          K.txt(box, 540, 1350, "FRIEND'S MAILBOX", "lab-fg mid");
          K.envelope(box, 540, 1392, 60, false);
          K.pop(tl, box, C.mailbox - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
