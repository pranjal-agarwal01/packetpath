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
          // No reply? The provider retries later, so the same event can arrive twice. Process each event ID once.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var a = K.card(svg, 380, 1070, 440, 80, null, { lit: true });
          K.txt(a, 380, 1081, "EVENT evt_42", "k-code mid");
          K.pop(tl, a, C.retries - 0.2);
          var b = K.card(svg, 380, 1180, 440, 80, null, { lit: true });
          K.txt(b, 380, 1191, "EVENT evt_42", "k-code mid");
          K.pop(tl, b, C.twice - 0.15);
          K.reveal(tl, K.txt(svg, 820, 1191, "AGAIN", "lab-fg mid"), C.twice);
          K.popIn(tl, K.cross(svg, 640, 1180, 20), C.process - 0.05);
          K.fade(tl, b, C.process, 1, 0.3, 0.4);
          K.pop(tl, G.pill(svg, 540, 1360, "SEEN THIS ID? SKIP IT", { align: "mid", size: 28, h: 50 }), C.id - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
