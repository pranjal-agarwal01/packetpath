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
          // They switched the firewall rules off globally. The fix: a regex engine with run-time guarantees, and staged rollouts.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var sw = el("g", {}, svg);
          el("rect", { x: 160, y: 1010, width: 120, height: 60, rx: 30, class: "card-fg" }, sw);
          var knob = el("circle", { cx: 250, cy: 1040, r: 22, class: "fg" }, sw);
          K.txt(sw, 310, 1050, "WAF RULES: OFF", "lab-fg");
          tl.fromTo(knob, { attr: { cx: 250 } }, { attr: { cx: 190 }, duration: 0.3, ease: "power2.out", immediateRender: false }, K.at(C.switched));
          K.txt(svg, 930, 1050, "14:07 UTC", "lab end sm");
          var eng = G.pill(svg, 540, 1180, "REGEX ENGINE WITH RUN-TIME LIMITS", { align: "mid", size: 24, h: 44 });
          K.pop(tl, eng, C.engine - 0.2);
          var st = el("g", {}, svg);
          [[1, 260], [3, 540], [7, 820]].forEach(function (s, k) {
            var g = el("g", {}, st);
            CF.fleet(g, s[1], 1330, s[0], 32, 22);
            K.txt(g, s[1], 1420, ["1 SERVER", "A FEW", "THEN ALL"][k], "lab-fg mid sm");
            K.pop(tl, g, C.staged - 0.2 + k * 0.3);
          });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
