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
          // The receiving server checks the message came from one of those servers.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), mv = el("g", {}, svg);
          K.seg(lines, [300, 1160], [760, 1160], "ln-dim");
          K.envelope(svg, 220, 1160, 120, true);
          K.txt(svg, 220, 1250, "FROM 203.0.113.7", "lab-fg mid sm");
          var rcv = K.server(svg, 860, 1150, 90, "RECEIVER");
          K.light(tl, rcv, C.receiving - 0.1);
          var q = G.pill(svg, 540, 1350, "IN THE BANK'S LIST?", { align: "mid", size: 26, h: 46, outline: true });
          K.pop(tl, q, C.checks - 0.15);
          K.popIn(tl, MA.verdict(svg, 450, 1440, "YES: SPF PASSES", true), C.servers - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
