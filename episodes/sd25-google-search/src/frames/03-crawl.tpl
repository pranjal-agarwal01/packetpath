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
          // Googlebot crawls: it downloads each page and runs it, like a browser would.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), mv = el("g", {}, svg);
          GS.page(top, 190, 1200, { lit: true, label: "PAGE" });
          var path = GS.seg(lines, [266, 1200], [446, 1200], "ln");
          var bot = GS.cube(top, 520, 1200, 100, "GOOGLEBOT");
          var a = GS.arrow(lines, [604, 1200], [708, 1200], "ln-fg");
          var bw = GS.browser(top, 835, 1200, 230, 170);
          var rd = el("text", { x: 835, y: 1330, class: "lab-fg mid" }, bw);
          rd.textContent = "RENDERED";
          var like = G.pill(svg, 540, 1452, "RUNS IT LIKE A BROWSER", { align: "mid", size: 28 });
          GS.popIn(tl, bot, C.googlebot - 0.15);
          G.draw(tl, path, GS.at(C.crawls - 0.1), 0.35);
          // the page is downloaded into Googlebot
          var got = GS.travel(tl, GS.doc(mv), [250, 1200], [500, 1200], C.downloads - 0.1, 0.6);
          GS.show(tl, bot.hi, got - 0.1, 0.25);
          GS.drawArrow(tl, a, C.runs - 0.15, 0.3);
          GS.popIn(tl, bw, C.runs + 0.05);
          GS.pop(tl, like, C.browser - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
