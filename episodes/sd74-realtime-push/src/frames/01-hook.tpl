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
          // Hook (and the cover): your chat app shows a new message instantly; four ways to push it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var ph = el("g", {}, svg);
          K.phone(ph, 540, 1090, null, 1.1);
          el("rect", { x: 500, y: 1030, width: 76, height: 34, rx: 10, class: "card-fg" }, ph);
          el("rect", { x: 504, y: 1078, width: 60, height: 34, rx: 10, class: "card" }, ph);
          var ways = el("g", {}, svg);
          ["POLL", "LONG POLL", "SSE", "WEBSOCKET"].forEach(function (s, k) {
            K.card(ways, 195 + k * 230, 1290, 210, 76, s, { lit: true, size: 22 });
          });
          var p = G.pill(svg, 540, 1430, "4 WAYS TO PUSH IT", { align: "mid", size: 30, h: 54 });
          K.punch(tl, ph, C.message - 0.05, 1.05);
          K.punch(tl, ways, C.four - 0.05, 1.04);
          K.punch(tl, p, C.push - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
