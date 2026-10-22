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
          // A worker crashes mid-job; the ticket stays until the job is done, so another worker retries it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg), mv = el("g", {}, svg);
          QU.rail(top, 140, 560, 1250);
          var w1 = QU.worker(top, 820, 1150);
          var w1d = QU.worker(top, 820, 1150, "dead");
          w1d.setAttribute("opacity", 0);
          QU.worker(top, 820, 1360);
          [440, 370, 300].forEach(function (x) { QU.ticket(mv, x, 1250); });
          var job = QU.ticket(mv, 0, 0);
          tl.set(job, { x: 686, y: 1150 }, 0);
          tl.fromTo(w1d, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.crashes - 0.05);
          var no = QU.cross(svg, 916, 1104);
          tl.fromTo(no, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.crashes + 0.05);
          // the unfinished ticket goes back to the front of the queue...
          QU.move(tl, job, [686, 1150], [510, 1250], C.removed - 0.1, 0.55);
          var kept = G.pill(svg, 350, 1110, "NOT REMOVED UNTIL DONE", { align: "mid", size: 24, outline: true });
          QU.pop(tl, kept, C.until - 0.1);
          // ...and another worker picks it up
          QU.move(tl, job, [510, 1250], [686, 1360], C.retries - 0.3, 0.55);
          var ok = QU.check(svg, 916, 1314, 16);
          tl.fromTo(ok, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.retries + 0.35);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
