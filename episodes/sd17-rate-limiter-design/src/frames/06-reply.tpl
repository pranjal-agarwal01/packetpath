<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .code { font: 600 92px "Geist Mono", monospace; fill: #f2f2f0; letter-spacing: 0.02em; }
        .msg { font: 500 32px "Geist Mono", monospace; fill: #c9c9c7; letter-spacing: 0.06em; }
        .hdr { font: 500 32px "Geist Mono", monospace; fill: #f2f2f0; }
        .note { font: 400 24px "Geist Mono", monospace; fill: #6e6e6c; letter-spacing: 0.06em; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg></div>
      </div>
      <script>
        /*__LIB__*/
        /*__SCENE__*/
        /*__CUES__*/
        (function () {
          // Over the limit? Send a 429, with a Retry-After header saying when to come back.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var over = G.pill(svg, 540, 1060, "OVER THE LIMIT", { align: "mid", size: 28, outline: true });
          RL.pop(tl, over, C.limit - 0.15);
          var card = el("g", {}, svg);
          el("rect", { x: 170, y: 1120, width: 740, height: 330, rx: 16, class: "card-fg" }, card);
          el("text", { x: 220, y: 1238, class: "code" }, card).textContent = "429";
          el("text", { x: 220, y: 1296, class: "msg" }, card).textContent = "TOO MANY REQUESTS";
          el("path", { d: "M220 1330H860", class: "ln-dim" }, card);
          var h = el("g", {}, card);
          el("text", { x: 220, y: 1392, class: "hdr" }, h).textContent = "Retry-After: 30";
          el("text", { x: 860, y: 1392, class: "note", "text-anchor": "end" }, h).textContent = "(example)";
          RL.pop(tl, card, C.r429 - 0.12);
          tl.fromTo(h, { opacity: 0, x: -12 }, { opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }, C.retryafter - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
