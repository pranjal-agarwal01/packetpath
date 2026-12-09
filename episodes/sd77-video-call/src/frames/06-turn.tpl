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
          // If firewalls block that, a TURN server relays the video between you.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var p = VC.pair(svg, 1080);
          var wall = el("g", {}, svg);
          K.seg(wall, [330, 1080], [500, 1080], "ln-dim");
          el("rect", { x: 510, y: 1020, width: 40, height: 120, rx: 4, class: "card-fg" }, wall);
          K.txt(wall, 530, 1000, "FIREWALL", "lab mid sm");
          K.pop(tl, wall, C.firewalls - 0.2);
          var s = K.server(svg, 540, 1300, 80, "TURN SERVER");
          K.pop(tl, s, C.turn - 0.25);
          var rel = el("g", {}, svg);
          K.arrow(rel, [310, 1200], [465, 1300]);
          K.arrow(rel, [615, 1300], [770, 1200]);
          K.reveal(tl, rel, C.relays - 0.1, 0.35);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
