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
          // Four: the app encrypts it with a fresh key, which is locked with UIDAI's public key.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var otp = K.card(svg, 300, 1110, 260, 90, null, { lit: true });
          K.txt(otp, 300, 1121, "OTP 482917", "k-code mid");
          var l1 = el("g", {}, svg);
          K.lock(l1, 300, 1240, 1);
          K.key(l1, 300, 1330, 1.1);
          K.txt(l1, 300, 1400, "FRESH KEY", "lab-fg mid sm");
          K.pop(tl, l1, C.fresh - 0.15);
          K.fade(tl, otp, C.encrypts, 1, 0.4, 0.4);
          var l2 = el("g", {}, svg);
          K.lock(l2, 760, 1240, 1);
          K.key(l2, 760, 1330, 1.1);
          K.txt(l2, 760, 1400, "UIDAI PUBLIC KEY", "lab-fg mid sm");
          var a = K.arrow(svg, [380, 1330], [660, 1330], "ln");
          K.drawArrow(tl, a, C.locked - 0.15, 0.4);
          K.pop(tl, l2, C.public - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
