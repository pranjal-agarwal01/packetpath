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
          // Your friend's app then pulls it from that mailbox, often over IMAP.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), mv = el("g", {}, svg);
          K.seg(lines, [380, 1170], [780, 1170], "ln-dim");
          var box = K.card(top, 250, 1170, 260, 130, null, { lit: true });
          K.txt(top, 250, 1162, "MAILBOX", "lab-fg mid");
          K.envelope(top, 250, 1200, 50, false);
          K.phone(top, 870, 1170, "FRIEND'S APP");
          K.travel(tl, EM.letter(mv), [380, 1170], [800, 1170], C.pulls - 0.1, 0.8);
          K.pop(tl, EM.proto(svg, 540, 1420, "OFTEN IMAP"), C.imap - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
