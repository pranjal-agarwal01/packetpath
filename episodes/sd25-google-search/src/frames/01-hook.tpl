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
          // Hook (and the cover): your search does not go out to the web; it goes into Google's index.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          // a fork under the search box: crossed out toward the web, a solid arrow into the index
          GS.seg(lines, [492, 1102], [357, 1234], "dash");
          GS.arrow(lines, [588, 1102], [740, 1208], "ln-fg");
          var box = GS.search(top, 540, 1050, 560, 88, "how does dns work", 32);
          GS.globe(top, 300, 1290, 72);
          var web = el("text", { x: 300, y: 1428, class: "lab mid" }, top);
          web.textContent = "THE WEB";
          var idx = GS.cyl(top, 780, 1236, 92, 26, 118, { lit: true, label: "GOOGLE'S INDEX" });
          var no = GS.cross(svg, 424, 1168);
          G.pill(svg, 970, 925, "SIMPLIFIED", { align: "end", size: 22, outline: true, h: 40 });
          // frame 1 is the cover: everything above is on screen at t = 0; only pulses on the words
          GS.punch(tl, box, C.search - 0.05, 1.04);
          GS.punch(tl, no, C.web - 0.05, 1.3);
          GS.punch(tl, idx, C.index - 0.05, 1.08);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
