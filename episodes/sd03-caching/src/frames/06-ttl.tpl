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
          // TTL: every copy gets a timer, and it expires when the timer runs out.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var r = CS.scene(svg);
          var it = CS.item(svg);
          it.setAttribute("opacity", 1);
          var cx = 870, cy = 1032, R = 24, len = 2 * Math.PI * R;
          var track = el("circle", { cx: cx, cy: cy, r: R, class: "ring-t", opacity: 0 }, svg);
          var ring = el("circle", { cx: cx, cy: cy, r: R, class: "ring", opacity: 0, transform: "rotate(-90 " + cx + " " + cy + ")",
            "stroke-dasharray": len.toFixed(1) + " " + len.toFixed(1), "stroke-dashoffset": 0 }, svg);
          tl.fromTo(it, { opacity: 1 }, { opacity: 0.55, duration: 0.4, immediateRender: false }, C.old - 0.1);
          tl.fromTo([track, ring], { opacity: 0 }, { opacity: 1, duration: 0.3 }, C.timer - 0.1);
          tl.fromTo(ring, { attr: { "stroke-dashoffset": 0 } }, { attr: { "stroke-dashoffset": len }, duration: Math.max(0.8, C.expires - C.timer), ease: "none", immediateRender: false }, C.timer);
          var ttl = G.pill(svg, 790, 1250, "TTL · TIME TO LIVE", { align: "mid", size: 28 });
          tl.fromTo(ttl, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, C.ttl - 0.05);
          tl.fromTo([it, track, ring], { opacity: 1 }, { opacity: 0, duration: 0.35, immediateRender: false }, C.expires + 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
