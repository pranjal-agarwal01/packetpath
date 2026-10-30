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
          // Who uses it, and how many? A hundred users and a hundred million need different designs.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var few = el("g", {}, svg);
          [-70, 0, 70].forEach(function (dx) { CQ.person(few, 270 + dx, 1195, 1); });
          var who = el("text", { x: 270, y: 1300, class: "lab-fg mid", "data-layout-allow-overlap": "" }, few);
          who.textContent = "WHO? HOW MANY?";
          var hundred = el("text", { x: 270, y: 1300, class: "lab-fg mid", opacity: 0, "data-layout-allow-overlap": "" }, few);
          hundred.textContent = "100 USERS";
          CQ.pop(tl, few, C.who - 0.15);
          CQ.swap(tl, who, hundred, C.hundred - 0.1);
          var many = el("g", {}, svg);
          CQ.crowd(many, 780, 1175, 6, 4, 44);
          el("text", { x: 780, y: 1300, class: "lab-fg mid" }, many).textContent = "100 MILLION";
          CQ.pop(tl, many, C.million - 0.15);
          var diff = G.pill(svg, 540, 1440, "DIFFERENT DESIGNS", { align: "mid", size: 30, h: 54 });
          CQ.pop(tl, diff, C.different - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
