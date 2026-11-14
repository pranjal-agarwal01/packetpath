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
          // That issuer debits your linked account, texts you, and the answer flows back to the plaza.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          FT.bank(top, 200, 1100, "ISSUER", true);
          var acct = K.card(top, 560, 1080, 280, 110, null, { lit: true });
          K.txt(acct, 560, 1070, "YOUR ACCOUNT", "lab-fg mid sm");
          K.txt(acct, 560, 1110, "− TOLL", "lab mid sm");
          K.pop(tl, acct, C.debits - 0.15);
          var ph = el("g", {}, svg);
          K.phone(ph, 870, 1100, null, 0.8);
          K.envelope(ph, 870, 1090, 50, true);
          K.pop(tl, ph, C.texts - 0.15);
          var back = K.arrow(lines, [800, 1320], [280, 1320]);
          K.drawArrow(tl, back, C.answer - 0.2, 0.5);
          K.reveal(tl, K.txt(svg, 540, 1300, "RESPONSE → BACK TO THE PLAZA", "lab mid sm"), C.answer);
          K.pop(tl, G.pill(svg, 540, 1430, "TOLL PAID", { align: "mid", size: 32, h: 58 }), C.plaza - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
