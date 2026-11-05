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
          // Hook (and the cover): your inbox doesn't trust the From line; it checks three DNS records first.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var mail = K.sheet(svg, 170, 1030, 740, [{ t: "From: alerts@bank.example" }, { t: "Subject: Verify your account", c: "k-code-d" }]);
          var q = K.qmark(svg, 870, 1080, 24);
          var chips = ["SPF", "DKIM", "DMARC"].map(function (t, k) {
            return G.pill(svg, 300 + k * 240, 1290, t, { align: "mid", size: 32, h: 60, outline: true });
          });
          K.txt(svg, 540, 1370, "3 DNS RECORDS", "lab-fg mid");
          var pill = G.pill(svg, 540, 1450, "CHECKED BEFORE YOUR INBOX", { align: "mid", size: 30, h: 54 });
          K.punch(tl, mail, C.from - 0.05, 1.03);
          K.punch(tl, q, C.trust - 0.05, 1.15);
          chips.forEach(function (c, k) { K.punch(tl, c, C.three - 0.05 + k * 0.1, 1.08); });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
