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
          // The API checks the request, saves it, and drops one job per channel onto a queue.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var api = K.card(svg, 200, 1180, 220, 100, "API", { lit: true, size: 30 });
          var ck = el("g", {}, svg);
          K.check(ck, 200, 1300, 22);
          K.txt(ck, 200, 1370, "CHECKED", "lab-fg mid sm");
          K.pop(tl, ck, C.checks - 0.15);
          var d = K.db(svg, 470, 1130, 70, 90, "SAVED", true);
          K.pop(tl, d, C.saves - 0.15);
          var jobs = el("g", {}, svg);
          [["PUSH JOB", 1080], ["EMAIL JOB", 1230]].forEach(function (r) {
            K.arrow(jobs, [560, 1170], [690, r[1]]);
            K.card(jobs, 810, r[1], 220, 76, r[0], { lit: true, size: 24 });
          });
          K.pop(tl, jobs, C.job - 0.2);
          K.pop(tl, G.pill(svg, 760, 1400, "ONE JOB PER CHANNEL", { align: "mid", size: 26, h: 46, outline: true }), C.queue - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
