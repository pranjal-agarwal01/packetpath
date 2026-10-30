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
          // When you search, Google ranks the matching pages, using signals like your language and location.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg);
          var box = GS.search(top, 540, 1036, 560, 76, "how does dns work", 28);
          GS.punch(tl, box, C.search - 0.05, 1.04);
          [0, 1, 2].forEach(function (k) {
            GS.pop(tl, GS.result(top, k, 1150 + k * 84, k === 0), C.ranks - 0.1 + k * 0.2);
          });
          var sig = el("text", { x: 217, y: 1460, class: "lab" }, svg);
          sig.textContent = "SIGNALS";
          GS.pop(tl, sig, C.signals - 0.1);
          var lang = G.pill(svg, 460, 1450, "LANGUAGE", { align: "mid", size: 26, h: 46 });
          GS.pop(tl, lang, C.language - 0.1);
          var loc = G.pill(svg, 645, 1450, "LOCATION", { align: "mid", size: 26, h: 46 });
          GS.pop(tl, loc, C.location - 0.1);
          // "like" your language and location: examples, so the row says there are more
          var more = el("text", { x: 749, y: 1460, class: "lab" }, svg);
          more.textContent = "+ MORE";
          GS.pop(tl, more, C.location - 0.02);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
