<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .bm { stroke: #f2f2f0; stroke-width: 5; stroke-linejoin: round; fill: none; }
        .bm-fill { fill: #f2f2f0; }
        .say { font: 600 64px "Geist", sans-serif; fill: #f2f2f0; letter-spacing: -0.02em; text-anchor: middle; }
        .sub { font: 400 32px "Geist Mono", monospace; fill: #8c8c8a; letter-spacing: 0.04em; text-anchor: middle; }
        .ripple { fill: none; stroke: #f2f2f0; stroke-width: 2; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg></div>
      </div>
      <script>
        /*__LIB__*/
        /*__CUES__*/
        (function () {
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          // a bookmark that fills on "save"
          var bm = el("g", {}, svg);
          var shape = "M480 1010H600V1180L540 1140L480 1180Z";
          var fill = el("path", { d: shape, class: "bm-fill", opacity: 0 }, bm);
          el("path", { d: shape, class: "bm" }, bm);
          var rip = el("circle", { cx: 540, cy: 1095, r: 40, class: "ripple", opacity: 0 }, svg);
          var say = el("text", { x: 540, y: 1290, class: "say" }, svg);
          say.textContent = "Save this.";
          var sub = el("text", { x: 540, y: 1342, class: "sub" }, svg);
          sub.textContent = "for your next interview";

          tl.fromTo(bm, { opacity: 0, scale: 0.6, svgOrigin: "540 1095" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }, 0.05);
          tl.fromTo(fill, { opacity: 0 }, { opacity: 1, duration: 0.12 }, C.save);
          tl.fromTo(bm, { scale: 1, svgOrigin: "540 1095" }, { scale: 1.18, duration: 0.12, ease: "power2.out", immediateRender: false }, C.save);
          tl.fromTo(bm, { scale: 1.18, svgOrigin: "540 1095" }, { scale: 1, duration: 0.4, ease: "back.out(2)", immediateRender: false }, C.save + 0.12);
          tl.fromTo(rip, { attr: { r: 60 }, opacity: 0.6 }, { attr: { r: 300 }, opacity: 0, duration: 0.8, ease: "power2.out", immediateRender: false }, C.save + 0.05);
          tl.fromTo(say, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, C.save + 0.05);
          tl.fromTo(sub, { opacity: 0 }, { opacity: 1, duration: 0.3 }, C.interview - 0.1);

          // follow for part two
          var next = G.pill(svg, 540, 1450, "FOLLOW FOR PART 2 →", { align: "mid", size: 32 });
          tl.fromTo(next, { opacity: 0, y: 24, scale: 0.8, transformOrigin: "50% 50%" }, { opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(2)" }, C.follow - 0.05);

          G.punches(tl, svg, [C.follow]);
          G.seam(tl, document.getElementById("__ID__-pw"), C, "pop");
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
