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
          // Can data be a little stale? Likes on a post can lag; a bank balance can't.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var stale = G.pill(svg, 540, 1040, "A LITTLE STALE?", { align: "mid", size: 30, h: 54 });
          CQ.pop(tl, stale, C.stale - 0.12);
          var likes = el("g", {}, svg);
          el("rect", { x: 120, y: 1110, width: 390, height: 310, rx: 16, class: "card-fg" }, likes);
          el("path", { d: "M315 1222C290 1204 276 1190 284 1172C291 1157 309 1158 315 1172C321 1158 339 1157 346 1172C354 1190 340 1204 315 1222Z", class: "cq-solid" }, likes);
          el("text", { x: 315, y: 1285, class: "lab-fg mid" }, likes).textContent = "LIKES ON A POST";
          var ok = el("g", {}, likes);
          CQ.check(ok, 230, 1365);
          el("text", { x: 262, y: 1375, class: "lab-fg" }, ok).textContent = "CAN LAG";
          CQ.pop(tl, likes, C.likes - 0.12);
          CQ.pop(tl, ok, C.lag - 0.1);
          var bank = el("g", {}, svg);
          el("rect", { x: 570, y: 1110, width: 390, height: 310, rx: 16, class: "card-fg" }, bank);
          el("path", { d: "M747 1190V1172A18 18 0 0 1 783 1172V1190", class: "ln-fg" }, bank);
          el("rect", { x: 735, y: 1188, width: 60, height: 44, rx: 6, class: "cq-solid" }, bank);
          el("text", { x: 765, y: 1285, class: "lab-fg mid" }, bank).textContent = "BANK BALANCE";
          var no = el("g", {}, bank);
          CQ.cross(no, 666, 1365);
          el("text", { x: 698, y: 1375, class: "lab-fg" }, no).textContent = "CAN'T LAG";
          CQ.pop(tl, bank, C.bank - 0.12);
          CQ.pop(tl, no, C.cant - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
