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
          // Hook (and the cover): a long link becomes a 7-character short link.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg);
          US.txt(top, 130, 1032, "LONG LINK", "lab");
          US.card(top, 540, 1086, 820, 72, US.LONG, { start: true, size: 28, cls: "card", tcls: "mono" });
          US.arrow(top, [540, 1134], [540, 1200], "ln");
          var sh = US.card(top, 540, 1262, 540, 96, "sho.rt/" + US.CODE, { size: 44 });
          US.txt(top, 540, 1356, "SHORT LINK", "lab-fg", { mid: true });
          var tri = G.pill(svg, 540, 1446, "7 CHARS → 3.5 TRILLION LINKS", { align: "mid", size: 28 });
          US.pulse(tl, sh, C.seven - 0.05, 1.06);
          US.pulse(tl, tri, C.trillion - 0.05, 1.08);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
