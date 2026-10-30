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
          // Instead it cuts every link in the backbone; the audit tool meant to stop it had a bug.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var bb = MO.backbone(svg, true);
          // every link breaks, one per spoken word: "cut", "every", "link"
          [C.cut, C.every, C.link].forEach(function (t, k) {
            var l = bb.links[k];
            tl.fromTo([l.base, l.on], { opacity: 1 }, { opacity: 0, duration: 0.25, immediateRender: false }, t - 0.06);
            MO.fade(tl, l.dead, t - 0.06, 0, 1, 0.25);
          });
          // with every link gone, the backbone's name goes grey too
          tl.fromTo(bb.lab, { fill: "#f2f2f0" }, { fill: "#8c8c8a", duration: 0.3, immediateRender: false }, C.link + 0.15);
          var tool = el("g", {}, svg);
          var sh = MO.shield(tool, 370, 1114);
          el("text", { x: 446, y: 1094, class: "lab-fg" }, tool).textContent = "AUDIT TOOL";
          el("text", { x: 446, y: 1136, class: "lab sm" }, tool).textContent = "MEANT TO STOP IT";
          MO.pop(tl, tool, C.tool - 0.15);
          var bug = G.pill(svg, 666, 1084, "BUG", { size: 28, h: 46 });
          MO.popIn(tl, bug, C.had - 0.1);
          MO.fade(tl, sh.tick, C.bug - 0.12, 1, 0, 0.2);
          G.draw(tl, sh.crack, C.bug - 0.12, 0.3);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
