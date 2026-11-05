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
          // Your request goes to it first, and it goes out to the website for you.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), mv = el("g", {}, svg);
          K.seg(lines, [290, 1180], [430, 1180], "ln");
          K.seg(lines, [650, 1180], [790, 1180], "ln");
          K.laptop(svg, 200, 1170, "YOU", 0.8);
          PX.proxy(svg, 540, 1180, "PROXY");
          var site = K.browser(svg, 880, 1180, 170, 130, "WEBSITE");
          K.travel(tl, K.packet(mv), [290, 1150], [430, 1150], C.firstw - 0.2, 0.45);
          K.travel(tl, K.packet(mv), [650, 1150], [790, 1150], C.outw - 0.1, 0.45);
          K.pop(tl, G.pill(svg, 540, 1400, "IT GOES OUT FOR YOU", { align: "mid", size: 30, h: 54 }), C.you - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
