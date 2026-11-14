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
          // When you log in, the server creates a session: a random ID, with your account stored next to it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg);
          K.laptop(svg, 200, 1100, "LOG IN", 0.7);
          var a = K.arrow(svg, [290, 1100], [700, 1100]);
          var srv = K.server(svg, 820, 1080, 80, null);
          K.drawArrow(tl, a, C.log - 0.1, 0.4);
          K.light(tl, srv, C.creates - 0.1);
          var st = K.sheet(svg, 190, 1230, 700, [{ t: "SESSIONS · ON THE SERVER", c: "lab-fg" },
            { t: "ID 7f3a9c2e  →  user 4821", c: "k-code" }], { lh: 56 });
          K.pop(tl, st, C.session - 0.15);
          K.reveal(tl, st.rows[1], C.random - 0.1);
          K.pop(tl, K.txt(svg, 540, 1440, "EXAMPLE VALUES", "lab mid sm"), C.account - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
