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
          // On every request, the server looks that ID up. Delete it, and you're logged out instantly.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), mv = el("g", {}, svg);
          K.seg(lines, [300, 1090], [700, 1090], "ln");
          K.browser(svg, 210, 1090, 170, 120, null);
          K.server(svg, 820, 1060, 80, null);
          K.travel(tl, K.packet(mv), [310, 1060], [700, 1060], C.request - 0.2, 0.5);
          var st = K.sheet(svg, 190, 1200, 700, [{ t: "ID 7f3a9c  →  user 4821", c: "k-code" }], { lh: 52 });
          K.fade(tl, st, C.looks - 0.1, 0.35, 1, 0.3);
          K.strike(tl, svg, 215, 860, 1240, C.delete - 0.05);
          K.popIn(tl, G.pill(svg, 540, 1400, "LOGGED OUT, INSTANTLY", { align: "mid", size: 28, h: 50 }), C.logged - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
