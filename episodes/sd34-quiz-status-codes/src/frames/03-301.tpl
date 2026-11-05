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
          // Three oh one: moved permanently. The page has a new address; update your links and bookmarks.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          SC.big(svg, "301");
          K.popIn(tl, SC.answer(svg, "MOVED PERMANENTLY"), C.moved - 0.12);
          var mv = el("g", {}, svg);
          K.txt(mv, 300, 1340, "/old-page", "k-code-d mid", 30);
          K.arrow(mv, [420, 1330], [560, 1330]);
          K.txt(mv, 730, 1340, "/new-page", "k-code mid", 30);
          K.pop(tl, mv, C.new - 0.15);
          K.pop(tl, K.txt(svg, 540, 1430, "UPDATE LINKS + BOOKMARKS", "lab-fg mid"), C.bookmarks - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
