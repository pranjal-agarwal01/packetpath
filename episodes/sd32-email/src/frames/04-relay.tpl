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
          // Then it connects to that mail server and relays the message, with SMTP again.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), mv = el("g", {}, svg);
          var link = K.seg(lines, [300, 1170], [760, 1170], "ln-fg");
          K.server(top, 220, 1150, 90, "OUTGOING");
          var rcv = K.server(top, 860, 1150, 90, "THEIR SERVER");
          K.txt(top, 860, 1300, "mail.example.com", "k-code-d mid", 26);
          G.draw(tl, link, K.at(C.connects - 0.1), 0.4);
          K.travel(tl, EM.letter(mv), [300, 1170], [760, 1170], C.relays - 0.1, 0.8);
          K.light(tl, rcv, C.relays + 0.6);
          K.pop(tl, EM.proto(svg, 540, 1420, "SMTP AGAIN"), C.smtp - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
