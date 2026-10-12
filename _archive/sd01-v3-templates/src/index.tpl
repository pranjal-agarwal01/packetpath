<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=1080, height=1920">
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>
      /*__CSS__*/
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #050505; }
      #root { position: relative; width: 100%; height: 100%; background: #050505; font-family: "Geist", sans-serif; }
      #bg { position: absolute; inset: 0; background: #050505; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="__TOTAL__" data-width="1080" data-height="1920">
      <div id="bg" class="clip" data-start="0" data-duration="__TOTAL__" data-track-index="0"></div>
      <div id="chrome" data-composition-id="chrome" data-composition-src="compositions/chrome.html" data-start="0" data-duration="__TOTAL__" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920"></div>
<!--__HOSTS__-->
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="__TOTAL__" data-track-index="4" data-track-kind="captions" data-width="1080" data-height="1920"></div>
      <audio id="vo" src="assets/voice.mp3" data-start="__VO__" data-duration="__VODUR__" data-track-index="5" data-volume="1"></audio>
<!--__TICKS__-->
<!--__BED__-->
    </div>
    <script>
      const tl = gsap.timeline({ paused: true });
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
