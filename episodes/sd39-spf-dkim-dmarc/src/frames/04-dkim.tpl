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
          // Second, DKIM: the bank's server signs each email, and the key to check it is in DNS.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var mail = K.sheet(svg, 140, 1030, 520, [{ t: "From: alerts@bank.example", c: "k-code sm" }, { t: "Verify your account", c: "k-code-d sm" }], { lh: 44, pad: 24 });
          var sig = el("g", {}, svg);
          el("rect", { x: 140, y: 1170, width: 520, height: 64, rx: 10, class: "pill" }, sig);
          var st = K.txt(sig, 400, 1210, "SIGNED: d=bank.example", "pill-t mid");
          K.pop(tl, sig, C.signs - 0.15);
          var dns = el("g", {}, svg);
          K.card(dns, 820, 1150, 260, 200, null, { lit: true });
          K.txt(dns, 820, 1100, "DNS", "lab-fg mid");
          K.key(dns, 820, 1165, 1.1);
          K.txt(dns, 820, 1220, "PUBLIC KEY", "lab mid sm");
          K.pop(tl, dns, C.dns - 0.25);
          K.pop(tl, G.pill(svg, 540, 1380, "ANYONE CAN CHECK THE SIGNATURE", { align: "mid", size: 26, h: 46, outline: true }), C.check - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
