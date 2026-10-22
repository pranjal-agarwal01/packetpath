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
          // The root points it to the .com servers, the top-level domain.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          DN.fan(lines, 0, "ln-dim");
          var f = DN.fan(lines, 1);
          DN.resolver(top);
          var root = DN.ns(top, 0); root.setAttribute("opacity", 0.4);
          var com = DN.ns(top, 1);
          // the root answers with a referral: it lights up, then the .com servers appear below it
          tl.fromTo(root, { opacity: 0.4 }, { opacity: 1, duration: 0.2, immediateRender: false }, C.root - 0.1);
          tl.fromTo(root, { opacity: 1 }, { opacity: 0.4, duration: 0.4, immediateRender: false }, C.points + 0.3);
          DN.pop(tl, com, C.points + 0.15);
          G.draw(tl, f, C.com - 0.35, 0.35);
          DN.travel(tl, req, DN.OUT, [[DN.inPt(1), 0.45]], C.com);
          var tld = G.pill(svg, 120, 1110, "TOP-LEVEL DOMAIN", { size: 30, h: 54 });
          DN.pop(tl, tld, C.toplevel - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
