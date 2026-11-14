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
          // The message center finds your phone and delivers it. If your phone is off, it holds the text and retries.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var sm = K.card(svg, 200, 1150, 260, 100, "SMSC", { lit: true, size: 30 });
          var tw = OT.tower(svg, 520, 1260, "YOUR CELL");
          K.pop(tl, tw, C.finds - 0.2);
          var ph = OT.phoneCode(svg, 850, 1180, "482 913");
          K.pop(tl, ph, C.delivers - 0.2);
          var hold = el("g", {}, svg);
          K.envelope(hold, 200, 1300, 90, true);
          K.txt(hold, 200, 1390, "HELD, RETRIED", "lab-fg mid sm");
          K.pop(tl, hold, C.holds - 0.2);
          K.pop(tl, K.txt(svg, 850, 1400, "PHONE OFF? IT WAITS", "lab mid sm"), C.off - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
