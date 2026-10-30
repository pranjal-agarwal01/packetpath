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
          // Indexing: Google works out what each page is about and stores it in a giant database.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg), mv = el("g", {}, svg);
          GS.page(top, 210, 1235, { lit: true, label: "PAGE" });
          var db = GS.cyl(top, 830, 1140, 100, 28, 150, { label: "THE INDEX" });
          var lit = GS.cyl(top, 830, 1140, 100, 28, 150, { lit: true });
          lit.setAttribute("opacity", 0);
          GS.punch(tl, db, C.indexing - 0.05, 1.05);
          // what the page is about: its topics come out of it one at a time...
          var CH = [["DNS", 1130, 1193], ["DOMAIN", 1210, 1243], ["IP ADDRESS", 1290, 1293]];
          var T = [C.works - 0.1, (C.works + C.about) / 2 - 0.1, C.about - 0.15];
          var chips = CH.map(function (c, k) {
            var p = G.pill(mv, 520, c[1], c[0], { align: "mid", size: 26, h: 46, outline: true });
            tl.fromTo(p, { x: -310, y: 1235 - c[1], opacity: 0, scale: 0.5, transformOrigin: "50% 50%" },
              { x: 0, y: 0, opacity: 1, scale: 1, duration: 0.5, ease: "power3.out" }, GS.at(T[k]));
            return p;
          });
          // ...and each lands as a row in the index
          chips.forEach(function (p, k) {
            var t = C.stores - 0.05 + k * 0.12;
            var row = el("text", { x: 830, y: CH[k][2] + 8, class: "gs-row mid", opacity: 0, "data-layout-allow-overlap": "" }, top);
            row.textContent = CH[k][0];
            tl.fromTo(p, { x: 0, y: 0, scale: 1 }, { x: 310, y: CH[k][2] - CH[k][1], scale: 0.8, duration: 0.5, ease: "power2.inOut", immediateRender: false }, t);
            tl.fromTo(p, { opacity: 1 }, { opacity: 0, duration: 0.15, immediateRender: false }, t + 0.4);
            GS.show(tl, row, t + 0.4, 0.15);
          });
          GS.show(tl, lit, C.stores + 0.4, 0.3);
          var giant = G.pill(svg, 540, 1460, "A GIANT DATABASE", { align: "mid", size: 28 });
          GS.pop(tl, giant, C.database - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
