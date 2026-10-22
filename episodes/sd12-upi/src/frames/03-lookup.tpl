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
          // NPCI finds which bank account the UPI ID points to.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          UP.seg(lines, [356, 1256], [482, 1256], "ln-dim");
          var out = UP.seg(lines, [638, 1256], [762, 1256], "ln-fg");
          var id = UP.card(top, 236, 1256, 240, 64, "friend@bank", { size: 26 });
          UP.txt(top, 236, 1330, "UPI ID", "lab", { mid: true });
          var hb = UP.hub(top, 560, 1256);
          var bk = UP.bank(top, 850, 1316, "THEIR BANK");
          var ac = UP.card(top, 850, 1430, 220, 52, "A/C FOUND", { size: 24, cls: "card" });
          UP.pop(tl, id, C.npci - 0.3);
          UP.travel(tl, req, [356, 1256], [[[486, 1256], 0.4]], C.finds - 0.1);
          UP.pulse(tl, hb, C.bank - 0.05, 1.08);
          tl.fromTo(out, { opacity: 0 }, { opacity: 1, duration: 0.3 }, C.points - 0.2);
          UP.pop(tl, bk, C.account - 0.2);
          UP.pop(tl, ac, C.points);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
