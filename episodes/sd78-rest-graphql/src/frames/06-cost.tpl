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
          // The cost: caching gets harder, and one heavy query can hurt.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var a = el("g", {}, svg);
          el("rect", { x: 170, y: 1060, width: 740, height: 110, rx: 14, class: "card-fg" }, a);
          K.txt(a, 210, 1108, "CACHING GETS HARDER", "lab-fg");
          K.txt(a, 210, 1146, "NO ONE URL PER RESOURCE TO CACHE", "lab sm");
          K.pop(tl, a, C.caching - 0.2);
          var b = el("g", {}, svg);
          el("rect", { x: 170, y: 1220, width: 740, height: 110, rx: 14, class: "card-fg" }, b);
          K.txt(b, 210, 1268, "ONE HEAVY QUERY", "lab-fg");
          var m = K.meter(b, 210, 1300, 400, 0.95);
          K.txt(b, 640, 1310, "SERVER LOAD", "lab sm");
          K.pop(tl, b, C.heavy - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
