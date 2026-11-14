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
          // One: DNS turns a name like google.com into an address your computer can reach.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var name = G.pill(svg, 230, 1100, "google.com", { align: "mid", size: 30, h: 56, outline: true });
          var a1 = K.arrow(svg, [380, 1100], [460, 1100]);
          var dns = K.cloud(svg, 580, 1110, "DNS", 0.9);
          var a2 = K.arrow(svg, [690, 1100], [745, 1100]);
          var ip = el("g", {}, svg);
          K.card(ip, 870, 1100, 230, 70, "203.0.113.7", { lit: true, size: 24, cls: "k-code mid" });
          K.txt(ip, 870, 1175, "EXAMPLE ADDRESS", "lab mid sm");
          K.pop(tl, name, C.name - 0.15);
          K.drawArrow(tl, a1, C.dns - 0.2);
          K.pop(tl, dns, C.dns - 0.15);
          K.drawArrow(tl, a2, C.address - 0.3);
          K.pop(tl, ip, C.address - 0.15);
          var pc = K.laptop(svg, 540, 1360, "YOUR COMPUTER CAN REACH IT", 0.8);
          K.pop(tl, pc, C.computer - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
