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
          // The server picks a cipher and answers with its own public key share.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          TL.ends(svg);
          var a = K.arrow(svg, [770, 1150], [310, 1150]);
          K.drawArrow(tl, a, C.answers - 0.15, 0.4);
          var m = TL.msg(svg, "SERVER HELLO", [{ t: "cipher: AES" }, { t: "key share: B" }]);
          K.pop(tl, m.box, C.picks - 0.15);
          K.pop(tl, m.rows[0], C.picks - 0.15);
          K.pop(tl, m.rows[1], C.cipher - 0.15);
          K.pop(tl, m.rows[2], C.share - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
