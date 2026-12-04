// Copyright (c) 2026 Martial Systems LLC. All rights reserved.
// Stops the flash when a visitor clicks the link to the page they are already on.
// Without this the browser reloads the page, and the hero image repaints.
// It scrolls to the top and drops any #fragment from the address bar, so the
// logo on "/#company" leaves a clean "/".
// Include with <script src="/tools/same-page.js" defer></script> (copy it to /same-page.js on the site).
(function () {
  "use strict";
  function norm(u) { return u.origin + u.pathname.replace(/\/index\.html$/, "/").replace(/\.html$/, "").replace(/\/+$/, "") + u.search; }
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href]");
    if (!a || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    if (a.target && a.target !== "_self") return;
    var to = new URL(a.href, location.href);
    if (to.origin !== location.origin || norm(to) !== norm(location)) return;
    if (to.hash && to.hash !== "#") return; // in-page anchors keep their normal jump
    e.preventDefault();
    if (location.hash) history.replaceState(null, "", to.pathname + to.search);
    window.scrollTo({ top: 0, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
  });
})();
