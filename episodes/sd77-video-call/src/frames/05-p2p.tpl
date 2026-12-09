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
          // With those addresses, the two try to connect directly, peer to peer.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var p = VC.pair(svg, 1170);
          var ad = el("g", {}, svg);
          K.txt(ad, 220, 1310, "203.0.113.7", "k-code-d mid", 26);
          K.txt(ad, 860, 1310, "198.51.100.4", "k-code-d mid", 26);
          K.pop(tl, ad, C.addresses - 0.2);
          var ar = K.arrow(svg, [330, 1170], [740, 1170]);
          K.drawArrow(tl, ar, C.connect - 0.1, 0.45);
          K.popIn(tl, G.pill(svg, 540, 1430, "PEER TO PEER", { align: "mid", size: 30, h: 54 }), C.peer - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
