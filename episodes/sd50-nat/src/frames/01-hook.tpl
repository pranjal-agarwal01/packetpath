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
          // Hook (and the cover): one public IP for the whole home, shared through one table.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          NT.house(svg, 140, 640, 1420, 230);
          var devs = el("g", {}, svg);
          K.phone(devs, 230, 1330, null, 0.6);
          K.laptop(devs, 380, 1340, null, 0.7);
          var tv = el("g", {}, devs);
          el("rect", { x: 490, y: 1290, width: 110, height: 70, rx: 6, class: "card-fg" }, tv);
          el("path", { d: "M530 1380H560", class: "ln-fg" }, tv);
          var r = NT.router(svg, 390, 1180, null);
          var c = K.cloud(svg, 860, 1150, "INTERNET", 0.8);
          var one = G.pill(svg, 860, 1300, "1 PUBLIC IP", { align: "mid", size: 28, h: 50 });
          var tab = el("g", {}, svg);
          K.card(tab, 860, 1410, 300, 80, null, { lit: true });
          K.txt(tab, 860, 1420, "+ ONE TABLE", "lab-fg mid");
          K.punch(tl, one, C.one - 0.05, 1.08);
          K.punch(tl, tab, C.table - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
