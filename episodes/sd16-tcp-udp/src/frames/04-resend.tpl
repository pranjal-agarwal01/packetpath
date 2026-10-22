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
          // One goes missing: it's sent again, and everything behind it waits.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg), pk = el("g", {}, svg), fx = el("g", {}, svg);
          TU.net(top);
          TU.slots(top, 4);
          var p1 = TU.pkt(pk, 1), p2 = TU.pkt(pk, 2), p3 = TU.pkt(pk, 3), p4 = TU.pkt(pk, 4);
          // all four leave at once at the start of the panel (never before t = 0); 2 is lost on "missing"
          TU.send(tl, p1, 0, Math.max(0.05, C.missing - 0.9), 0.8);
          TU.lose(tl, fx, p2, Math.max(0.2, C.missing - 0.7), 0.5);
          TU.send(tl, p3, 2, Math.max(0.35, C.missing - 0.5), 0.8);
          TU.send(tl, p4, 3, Math.max(0.5, C.missing - 0.3), 0.8);
          // 3 and 4 have arrived but can't be used yet
          tl.fromTo([p3, p4], { opacity: 1 }, { opacity: 0.35, duration: 0.3, immediateRender: false }, C.missing + 0.45);
          var wait = G.pill(svg, 700, 1392, "WAITING", { align: "mid", size: 24, h: 36, outline: true });
          TU.pop(tl, wait, C.everything - 0.1);
          // the resend: the same packet 2, slower, lands in its slot; then the line moves on
          var r2 = TU.pkt(pk, 2);
          TU.send(tl, r2, 1, C.again - 0.2, Math.max(1.2, C.waits - C.again - 0.15));
          var again = G.pill(svg, 540, 1110, "SENT AGAIN", { align: "mid", size: 30, h: 54 });
          TU.pop(tl, again, C.again - 0.1);
          tl.fromTo([p3, p4], { opacity: 0.35 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.waits - 0.05);
          tl.fromTo(wait, { opacity: 1 }, { opacity: 0, duration: 0.25, immediateRender: false }, C.waits - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
