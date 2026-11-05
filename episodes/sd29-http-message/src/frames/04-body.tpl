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
          // Last, a body, but only when you're sending something, like a form, with POST.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var req = K.sheet(svg, 180, 1030, 720, [{ t: "POST /signup" }, { t: "Host: example.com", c: "k-code-d" },
            { t: " " }, { t: "name=ana&city=pune" }], { lh: 56 });
          var body = HT.tag(svg, 700, 1250, "BODY");
          K.pop(tl, req.rows[3], C.body - 0.1);
          K.pop(tl, body, C.body);
          K.pop(tl, G.pill(svg, 540, 1360, "ONLY WHEN SENDING, LIKE A FORM", { align: "mid", size: 26, h: 46, outline: true }), C.form - 0.15);
          K.punch(tl, req.rows[0], C.post - 0.05, 1.08);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
