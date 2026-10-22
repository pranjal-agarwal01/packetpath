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
          // A's requests pile up waiting on B, until A runs out of threads and connections.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          var a = CF.svc(top, 330, "A"), b = CF.svc(top, 750, "B");
          CF.link(lines, a, b);
          CF.slowNow(b);
          var chips = CF.pile(svg, 330, 5);
          CF.stack(tl, chips, C.pile - 0.15, Math.max(0.14, (C.until - C.pile) / 5));
          var wait = el("text", { x: 420, y: 1110, class: "lab" }, svg);
          wait.textContent = "WAITING";
          CF.pop(tl, wait, C.waiting - 0.05);
          // A's thread pool fills to the top
          var bar = el("g", {}, svg);
          el("text", { x: 190, y: 1392, class: "lab" }, bar).textContent = "A'S THREADS";
          el("rect", { x: 190, y: 1410, width: 560, height: 22, rx: 11, class: "trk" }, bar);
          var f = el("rect", { x: 190, y: 1410, width: 120, height: 22, rx: 11, class: "trk-f" }, bar);
          var full = el("text", { x: 770, y: 1429, class: "lab-fg" }, bar);
          full.textContent = "FULL";
          tl.fromTo(bar, { opacity: 0 }, { opacity: 1, duration: 0.3 }, C.threads - 0.5);
          tl.fromTo(f, { attr: { width: 120 } }, { attr: { width: 560 }, duration: 0.9, ease: "power2.inOut", immediateRender: false }, C.threads - 0.3);
          tl.fromTo(full, { opacity: 0 }, { opacity: 1, duration: 0.25 }, C.connections - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
