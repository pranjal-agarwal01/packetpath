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
          // Then the server proves who it is, with a certificate signed by an authority your device trusts.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var cert = el("g", {}, svg);
          K.card(cert, 470, 1200, 560, 280, null, { lit: true });
          K.txt(cert, 470, 1110, "CERTIFICATE", "lab-fg mid");
          K.txt(cert, 470, 1180, "example.com", "k-code mid", 36);
          K.txt(cert, 470, 1240, "+ proof it holds the key", "k-code-d mid", 26);
          K.pop(tl, cert, C.certificate - 0.15);
          var seal = el("g", {}, svg);
          el("circle", { cx: 852, cy: 1250, r: 82, class: "card-fg" }, seal);
          K.txt(seal, 852, 1243, "SIGNED", "lab-fg mid sm");
          K.txt(seal, 852, 1275, "BY A CA", "lab mid sm");
          K.popIn(tl, seal, C.signed - 0.1);
          var ok = el("g", {}, svg);
          K.check(ok, 330, 1420, 20);
          K.txt(ok, 365, 1430, "YOUR DEVICE TRUSTS THAT CA", "lab-fg");
          K.pop(tl, ok, C.trusts - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
