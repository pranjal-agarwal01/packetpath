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
          // Minutes 0-5: clarify. Who uses it, what must it do, how big does it get?
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var b = IP.bar(svg, 1080, 0);
          IP.fill(tl, b, C.minutes - 0.1);
          var q = [G.bubble(svg, 400, 1250, "WHO USES IT?", { align: "mid", size: 30, tail: "mid" }),
                   G.bubble(svg, 680, 1335, "WHAT MUST IT DO?", { align: "mid", size: 30, tail: "mid" }),
                   G.bubble(svg, 400, 1420, "HOW BIG?", { align: "mid", size: 30, tail: "mid" })];
          IP.pop(tl, q[0], C.who - 0.1);
          IP.pop(tl, q[1], C.what - 0.1);
          IP.pop(tl, q[2], C.big - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
