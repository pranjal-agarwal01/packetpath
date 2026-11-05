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
          // February 28th, 2017. An engineer followed a playbook to remove a few servers used for S3 billing.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.person(svg, 190, 1110, 0.9);
          var pb = el("g", {}, svg);
          K.card(pb, 590, 1110, 560, 130, null, { lit: true });
          K.txt(pb, 590, 1095, "PLAYBOOK", "lab-fg mid");
          K.txt(pb, 590, 1140, "REMOVE A FEW BILLING SERVERS", "lab mid sm");
          K.pop(tl, pb, C.playbook - 0.15);
          var row = S3.rack(svg, 165, 1340, 12, 68);
          var bill = el("g", {}, svg);
          [0, 1].forEach(function (k) { el("rect", { x: 165 + k * 68 - 32, y: 1298, width: 64, height: 84, rx: 9, class: "s3-ring" }, bill); });
          K.txt(bill, 199, 1440, "BILLING", "lab-fg mid sm");
          K.pop(tl, bill, C.billing - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
