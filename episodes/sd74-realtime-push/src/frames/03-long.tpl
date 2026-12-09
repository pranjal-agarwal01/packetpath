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
          // Long polling: the server holds the request open until there's news, then replies.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var e = RT.ends(svg);
          var rq = K.arrow(svg, [260, 1060], [820, 1060]);
          K.drawArrow(tl, rq, C.request - 0.2, 0.4);
          var hold = el("g", {}, svg);
          K.txt(hold, 540, 1150, "HELD OPEN", "lab-fg mid");
          var m = K.meter(hold, 300, 1185, 480, 0.02);
          K.pop(tl, hold, C.holds - 0.1);
          tl.fromTo(m.fill, { attr: { d: "M300 1185H310" } }, { attr: { d: "M300 1185H780" }, duration: 1.2, ease: "none", immediateRender: false }, K.at(C.open));
          var rp = K.arrow(svg, [820, 1290], [260, 1290]);
          K.drawArrow(tl, rp, C.replies - 0.25, 0.4);
          K.reveal(tl, G.pill(svg, 540, 1290, "NEWS", { align: "mid", size: 26, h: 46 }), C.news - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
