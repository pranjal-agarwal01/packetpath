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
          // Workers take tickets off the front of the queue one by one: the email, the stock.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), mv = el("g", {}, svg);
          QU.rail(top, 160, 620, 1240);
          QU.worker(top, 830, 1150);
          QU.worker(top, 830, 1360);
          var XS = [570, 500, 430, 360];
          var ts = XS.map(function (x) { return QU.ticket(mv, x, 1240); });
          // the front ticket goes to worker 1, the next one to worker 2; the line moves up each time
          QU.move(tl, ts[0], [0, 0], [190, -90], C.one - 0.2, 0.5);
          QU.hide(tl, ts[0], C.one + 0.3, 0.15);
          [1, 2, 3].forEach(function (k) { QU.move(tl, ts[k], [0, 0], [70, 0], C.one + 0.35, 0.35); });
          QU.move(tl, ts[1], [70, 0], [260, 120], C.email + 0.2, 0.5);
          QU.hide(tl, ts[1], C.email + 0.7, 0.15);
          [2, 3].forEach(function (k) { QU.move(tl, ts[k], [70, 0], [140, 0], C.email + 0.75, 0.35); });
          var a = G.pill(svg, 830, 1068, "SEND EMAIL", { align: "mid", size: 24 });
          var b = G.pill(svg, 830, 1452, "UPDATE STOCK", { align: "mid", size: 24 });
          QU.pop(tl, a, C.email - 0.1);
          QU.pop(tl, b, C.stock - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
