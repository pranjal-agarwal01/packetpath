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
          // Then headers: extra details, like which site it's for, what formats you accept, and your cookies.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var req = K.sheet(svg, 180, 1030, 720, [{ t: "GET /photos", c: "k-code-d" }, { t: "Host: example.com" },
            { t: "Accept: text/html" }, { t: "Cookie: session=42" }], { lh: 60 });
          var h = G.pill(svg, 540, 1360, "HEADERS = EXTRA DETAILS", { align: "mid", size: 26, h: 46, outline: true });
          K.pop(tl, h, C.headers - 0.1);
          [C.site, C.formats, C.cookies].forEach(function (t, k) { K.pop(tl, req.rows[k + 1], t - 0.15); });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
