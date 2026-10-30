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
          // Copies of the same page are grouped, and one is picked to show in results.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg);
          var pg = [300, 540, 780].map(function (x) { return GS.page(top, x, 1180); });
          var on = GS.page(top, 540, 1180, { lit: true });
          on.setAttribute("opacity", 0);
          var grp = el("rect", { x: 200, y: 1066, width: 680, height: 228, rx: 18, class: "gs-grp" }, svg);
          tl.fromTo(grp, { opacity: 0, scale: 1.05, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "power3.out" }, GS.at(C.grouped - 0.1));
          GS.show(tl, on, C.picked - 0.1, 0.25);
          tl.fromTo([pg[0], pg[2]], { opacity: 1 }, { opacity: 0.3, duration: 0.3, immediateRender: false }, GS.at(C.picked - 0.1));
          var ok = GS.check(svg, 600, 1254);
          GS.popIn(tl, ok, C.picked - 0.05);
          var shown = G.pill(svg, 540, 1420, "SHOWN IN RESULTS", { align: "mid", size: 28 });
          GS.pop(tl, shown, C.show - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
