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
          // Third, DMARC checks the From domain matches. If not, the bank's rule says spam folder, or reject.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var r = MA.rec(svg, 170, 1030, 740, "DMARC RECORD · bank.example", "v=DMARC1; p=reject");
          K.pop(tl, r.rows[1], C.dmarc);
          var m = G.pill(svg, 540, 1250, "FROM DOMAIN MATCHES?", { align: "mid", size: 28, h: 50 });
          K.pop(tl, m, C.matches - 0.15);
          var sp = G.pill(svg, 360, 1370, "SPAM FOLDER", { align: "mid", size: 26, h: 46, outline: true });
          var rj = G.pill(svg, 720, 1370, "REJECT", { align: "mid", size: 26, h: 46, outline: true });
          K.txt(svg, 540, 1380, "or", "lab mid");
          K.pop(tl, sp, C.spam - 0.15);
          K.pop(tl, rj, C.reject - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
