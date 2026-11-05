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
          // Then its own headers, like how long to cache it, and the body: the page, or some JSON.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var res = K.sheet(svg, 160, 1030, 760, [{ t: "200 OK", c: "k-code-d" }, { t: "Cache-Control: max-age=3600" },
            { t: " " }, { t: "<html> ... </html>" }], { lh: 56 });
          K.pop(tl, res.rows[1], C.cache - 0.15);
          K.pop(tl, res.rows[3], C.page - 0.15);
          var alt = G.pill(svg, 540, 1360, "OR SOME JSON: {\"id\": 42}", { align: "mid", size: 26, h: 46, outline: true });
          K.pop(tl, alt, C.json - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
