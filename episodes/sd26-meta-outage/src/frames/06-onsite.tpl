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
          // Their own remote tools were down too, so engineers went to the data centers in person.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          var link = MO.seg(lines, [320, 1204], [640, 1204], "ln");
          var dead = MO.seg(lines, [320, 1204], [640, 1204], "cut-l");
          dead.setAttribute("opacity", 0);
          var lap = MO.laptop(top, 230, 1200);
          var tl0 = el("text", { x: 230, y: 1312, class: "lab mid sm" }, top);
          tl0.textContent = "REMOTE TOOLS";
          var dc = MO.dc(top, 680, 1260, 100, "DATA CENTER");
          var x = MO.cross(svg, 230, 1196, 24);
          MO.popIn(tl, x, C.tools - 0.1);
          MO.fade(tl, link, C.tools - 0.05, 1, 0, 0.25);
          MO.fade(tl, dead, C.tools - 0.05, 0, 1, 0.25);
          MO.fade(tl, lap, C.down - 0.1, 1, 0.45);
          var eng = MO.person(svg, 870, 1210);
          tl.fromTo(eng, { opacity: 0, x: -24 }, { opacity: 1, x: 0, duration: 0.45, ease: "power3.out" }, C.engineers - 0.12);
          var fix = G.pill(svg, 540, 1440, "FIXED ON SITE", { align: "mid", size: 28 });
          MO.pop(tl, fix, C.go - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
