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
          // That server asks DNS for the MX record of your friend's domain: the address of its mail server.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          K.seg(lines, [300, 1170], [760, 1170], "ln-dim");
          K.server(top, 220, 1150, 90, "OUTGOING");
          var dns = K.server(top, 860, 1150, 90, "DNS");
          var q = G.bubble(svg, 330, 1060, "MX for example.com?", { size: 28 });
          K.pop(tl, q, C.mx - 0.2);
          K.light(tl, dns, C.domain - 0.1);
          var a = G.bubble(svg, 760, 1300, "mail.example.com", { size: 28, align: "end", tail: "right" });
          K.pop(tl, a, C.address - 0.15);
          K.pop(tl, G.pill(svg, 540, 1440, "MX = WHERE ITS MAIL GOES", { align: "mid", size: 26, h: 46, outline: true }), C.mail - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
