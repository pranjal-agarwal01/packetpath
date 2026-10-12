// Run in the Meta Business Suite reel composer (javascript_tool) BEFORE clicking "Add video".
// The composer creates its <input type=file> only on click and opens the system file picker, which the
// browser tools can't drive. This makes such inputs land in the page instead (labelled "pp video file input"),
// so `find` + `file_upload` can fill them. Reload the page to undo.
(() => {
  if (window.__ppPatched) return 'already patched';
  const orig = HTMLInputElement.prototype.click;
  HTMLInputElement.prototype.click = function () {
    if (this.type === 'file') {
      this.setAttribute('aria-label', 'pp video file input');
      if (!document.body.contains(this)) {
        this.style.position = 'fixed'; this.style.left = '0'; this.style.top = '0'; this.style.opacity = '0.01';
        document.body.appendChild(this);
      }
      window.__ppInput = this;
      return;
    }
    return orig.apply(this, arguments);
  };
  window.__ppPatched = true;
  return 'patched';
})()
