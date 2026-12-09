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
          // Fan-out on read: celebrity posts are merged in when you open the app.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var f = NF.feed(svg, 260, 1120, "YOUR FEED", ["981", "975"], { w: 220 });
          K.pop(tl, f, C.read - 0.25);
          var cp = NF.feed(svg, 260, 1330, "CELEBRITY", ["990"], { w: 220, lit: true, first: true });
          K.pop(tl, cp, C.celebrity - 0.25);
          var ph = K.phone(svg, 790, 1200, "OPEN THE APP", 1.1);
          var a1 = K.arrow(svg, [380, 1120], [720, 1185]);
          var a2 = K.arrow(svg, [380, 1330], [720, 1215]);
          var m = el("g", {}, svg);
          m.appendChild(a1); m.appendChild(a2);
          K.reveal(tl, m, C.merged - 0.1, 0.35);
          K.pop(tl, ph, C.open - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
