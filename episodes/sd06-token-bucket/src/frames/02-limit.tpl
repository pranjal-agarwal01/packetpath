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
          // A rate limiter sits in front of the API and caps how many requests each user gets.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          TB.seg(lines, [244, 1250], [470, 1180], "ln");
          TB.seg(lines, [610, 1180], [810, 1262], "ln");
          TB.user(top, "USER");
          TB.api(top);
          var gate = el("g", {}, top);
          el("rect", { x: 470, y: 1100, width: 140, height: 160, rx: 12, class: "card-fg" }, gate);
          el("path", { d: "M500 1150H580M500 1180H580M500 1210H580", class: "ln" }, gate);
          el("text", { x: 540, y: 1300, class: "lab-fg mid" }, gate).textContent = "RATE LIMITER";
          tl.fromTo(gate, { opacity: 0, y: -20 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, C.limiter - 0.25);
          var cap = G.pill(svg, 540, 1060, "A LIMIT PER USER", { align: "mid", size: 26 });
          TB.pop(tl, cap, C.caps - 0.05);
          [0, 1, 2].forEach(function (k) {
            TB.travel(tl, req, [244, 1250], [[[540, 1180], 0.25], [[810, 1262], 0.25]], C.caps + 0.1 + k * 0.32);
          });
          TB.travel(tl, req, [244, 1250], [[[470, 1180], 0.22]], C.user - 0.1);
          var no = TB.cross(svg, 445, 1150);
          tl.fromTo(no, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.user + 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
