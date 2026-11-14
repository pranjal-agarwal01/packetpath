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
          // January 31st, 2017. Heavy spam load made GitLab's replica database fall behind the primary.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var g = GL.pair(svg, 1030);
          var ar = K.arrow(svg, [430, 1090], [650, 1090]);
          K.reveal(tl, K.txt(svg, 540, 1070, "COPY", "lab mid sm"), C.replica - 0.2);
          K.pop(tl, G.pill(svg, 300, 1330, "SPAM LOAD", { align: "mid", size: 26, h: 46, outline: true }), C.spam - 0.12);
          var m = K.meter(svg, 600, 1330, 360, 0.15);
          K.reveal(tl, K.txt(svg, 780, 1300, "LAG", "lab mid sm"), C.behind - 0.4);
          tl.fromTo(m.fill, { attr: { d: "M600 1330H654" } }, { attr: { d: "M600 1330H960" }, duration: 1.6, ease: "power1.in", immediateRender: false }, K.at(C.behind - 0.3));
          K.reveal(tl, K.txt(svg, 780, 1400, "FALLING BEHIND", "lab-fg mid"), C.behind);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
