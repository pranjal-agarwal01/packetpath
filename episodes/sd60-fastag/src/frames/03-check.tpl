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
          // The lane checks it against a synced list of blocked and low-balance tags, so a bad tag is caught right there.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var list = K.sheet(svg, 200, 1020, 680, [{ t: "EXCEPTION LIST (SYNCED)", c: "lab-fg" }, { t: "29C1…  BLACKLISTED", c: "k-code-d" },
            { t: "7A44…  LOW BALANCE", c: "k-code-d" }], { lh: 54 });
          K.pop(tl, list, C.synced - 0.2);
          K.punch(tl, list.rows[1], C.blocked - 0.05, 1.04);
          K.punch(tl, list.rows[2], C.low - 0.05, 1.04);
          var ok = el("g", {}, svg);
          K.check(ok, 330, 1320, 22);
          K.txt(ok, 370, 1330, "YOUR TAG: NOT LISTED", "lab-fg");
          K.pop(tl, ok, C.bad - 0.4);
          K.pop(tl, G.pill(svg, 540, 1440, "BAD TAG? CAUGHT AT THE LANE", { align: "mid", size: 24, h: 44, outline: true }), C.caught - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
