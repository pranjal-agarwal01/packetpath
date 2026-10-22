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
          // The app sends the request through its bank to NPCI, which runs UPI.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          UP.seg(lines, [258, 1256], [470, 1256], "ln-dim");
          UP.seg(lines, [632, 1256], [744, 1256], "ln-dim");
          var ph = UP.phone(top, 190, 1256, "YOU");
          var bk = UP.bank(top, 550, 1316, "APP'S BANK");
          var hb = UP.hub(top, 830, 1256);
          var to = UP.card(top, 222, 1086, 224, 56, "TO friend@bank", { size: 22, cls: "card" });
          var runs = G.pill(svg, 830, 1380, "NPCI RUNS UPI", { align: "mid", size: 26 });
          UP.pop(tl, ph, C.pay - 0.3);
          UP.pop(tl, to, C.pay);
          UP.pop(tl, bk, C.bank - 0.35);
          var t = UP.travel(tl, req, [258, 1256], [[[470, 1256], 0.45]], C.request - 0.05);
          UP.pop(tl, hb, C.npci - 0.35);
          UP.travel(tl, req, [632, 1256], [[[750, 1256], 0.35]], Math.max(t + 0.1, C.npci - 0.25));
          UP.pop(tl, runs, C.runs - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
