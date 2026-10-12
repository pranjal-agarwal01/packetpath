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
          // NoSQL documents: each holds the fields it needs, and the shape can change.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var a = SQ.doc(svg, 140, 1060, 340, ["name: Asha", "city: Pune"], "DOCUMENT 1");
          var b = SQ.doc(svg, 560, 1060, 360, ["name: Ravi", "plan: pro", "tags: [admin]", "+ team: core"], "DOCUMENT 2");
          var extra = b.lines[3];
          extra.setAttribute("class", "cell-fg");
          extra.setAttribute("opacity", 0);
          SQ.pulse(tl, a, C.document, 1.04);
          b.lines.slice(0, 3).forEach(function (l, i) { tl.fromTo(l, { opacity: 0.35 }, { opacity: 1, duration: 0.2 }, C.fields + i * 0.12); });
          tl.fromTo(extra, { opacity: 0, x: -10 }, { opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }, C.change - 0.1);
          var flex = G.pill(svg, 540, 1440, "FLEXIBLE SHAPE", { align: "mid", size: 28 });
          SQ.pop(tl, flex, C.shape - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
