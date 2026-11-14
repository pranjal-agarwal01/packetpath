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
          // Four: billions of chat messages, fetched by channel. Discord stored theirs in Cassandra. NoSQL.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var box = K.card(svg, 540, 1150, 560, 250, null, {});
          K.txt(svg, 540, 1060, "#GENERAL", "lab-fg mid sm");
          var bs = el("g", {}, svg);
          [[300, 1090, 300, 0], [480, 1145, 300, 1], [300, 1200, 240, 0]].forEach(function (b) { QS.bubble(bs, b[0], b[1], b[2], b[3]); });
          K.pop(tl, bs, C.billions - 0.15);
          K.reveal(tl, K.txt(svg, 540, 1325, "ONE CHANNEL = ONE PARTITION", "lab mid sm"), C.channel - 0.1);
          K.pop(tl, G.pill(svg, 540, 1380, "DISCORD · CASSANDRA", { align: "mid", size: 24, h: 44, outline: true }), C.discord - 0.12);
          K.popIn(tl, QS.answer(svg, "NOSQL"), C.nosql - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
