// Copyright (c) 2026 Martial Systems LLC. All rights reserved.
// Sets --header-h from the real sticky header and jumps to hash targets after
// the mobile menu has closed, so the heading lands just below the bar.
(function () {
  var GAP = 8;

  function headerEl() {
    return document.querySelector("[data-nav], .site-chrome, .site-head, .topbar, header.top, header");
  }

  function stickyBottom() {
    var best = 0;
    document.querySelectorAll("[data-nav], .site-chrome, .site-head, .topbar, header, .transport").forEach(function (el) {
      var s = getComputedStyle(el);
      var r = el.getBoundingClientRect();
      if ((s.position === "sticky" || s.position === "fixed") && r.top >= -2 && r.top <= 8 && r.bottom > 20 && r.bottom > best) {
        best = r.bottom;
      }
    });
    if (best < 1) {
      var el = headerEl();
      // At the top of the page the bar can sit below the preview strip; the
      // offset that matters once it sticks is its own height plus its CSS top.
      if (el) best = el.getBoundingClientRect().height + (parseFloat(getComputedStyle(el).top) || 0);
    }
    return best;
  }

  function syncHeaderH() {
    var h = Math.ceil(stickyBottom());
    if (h < 1) return;
    document.documentElement.style.setProperty("--header-h", h + GAP + "px");
  }

  function closeMenus() {
    var navRoot = document.getElementById("navMenuRoot") || document.querySelector(".nav-menu.is-open");
    if (navRoot) {
      navRoot.classList.remove("is-open");
      var b = navRoot.querySelector(".nav-menu-btn, #navMenuBtn");
      if (b) b.setAttribute("aria-expanded", "false");
    }
    var drawer = document.getElementById("drawer");
    if (drawer && !drawer.hidden) drawer.hidden = true;
    document.querySelectorAll(".nav-item.open").forEach(function (el) {
      el.classList.remove("open");
      var t = el.querySelector(".nav-top");
      if (t) t.setAttribute("aria-expanded", "false");
    });
    if (document.body.classList.contains("nav-open")) {
      document.body.classList.remove("nav-open");
      var mb = document.querySelector(".menu-btn, [data-menu]");
      if (mb) {
        mb.setAttribute("aria-expanded", "false");
        if (mb.classList.contains("menu-btn")) mb.textContent = "Menu";
      }
    }
  }

  function sameDoc(u) {
    function norm(p) {
      return (p || "/").replace(/\/index\.html$/i, "/").replace(/\/+$/, "/") || "/";
    }
    return u.origin === location.origin && norm(u.pathname) === norm(location.pathname) && u.search === location.search;
  }

  function nearTop(el) {
    if (el.tagName !== "H1" && !el.querySelector("h1")) return false;
    var docTop = window.scrollY + el.getBoundingClientRect().top;
    return docTop + el.getBoundingClientRect().height <= window.innerHeight * 0.5;
  }

  function jumpTo(hash) {
    syncHeaderH();
    var id = decodeURIComponent((hash || "").replace(/^#/, ""));
    var el = id && (document.getElementById(id) || document.getElementsByName(id)[0]);
    document.documentElement.style.scrollBehavior = "auto";
    if (el) {
      if (location.hash !== hash) {
        try {
          history.replaceState(null, "", hash);
        } catch (err) {
          location.hash = hash;
        }
      }
      // scrollIntoView is a no-op when the target is already on screen, even if
      // it sits well below the sticky bar. Set the scroll position from the
      // measured header and any scroll-margin on the target (negative margin
      // is used when the id is on a padded section).
      var pad = parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop);
      if (!isFinite(pad)) {
        var head = headerEl();
        pad = (head ? head.getBoundingClientRect().height : 0) + GAP;
      }
      var margin = parseFloat(getComputedStyle(el).scrollMarginTop);
      if (!isFinite(margin)) margin = 0;
      var docTop = window.scrollY + el.getBoundingClientRect().top;
      var y = docTop - pad - margin;
      // A heading near the top of the page (the page title) lands with the
      // page fully scrolled up, so the bars above the nav stay in view.
      if (nearTop(el)) y = 0;
      window.scrollTo(0, Math.max(0, Math.round(y)));
    } else if (hash) {
      location.hash = hash;
    }
  }

  function afterClose(fn) {
    closeMenus();
    requestAnimationFrame(function () {
      requestAnimationFrame(fn);
    });
  }

  function start() {
    syncHeaderH();
    if (typeof ResizeObserver === "function") {
      var el = headerEl();
      if (el) new ResizeObserver(syncHeaderH).observe(el);
    }
    if (location.hash && location.hash !== "#") jumpTo(location.hash);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
  window.addEventListener("resize", syncHeaderH);
  if (window.visualViewport) window.visualViewport.addEventListener("resize", syncHeaderH);


  function whenReady(fn) {
    var done = false;
    function go() {
      if (done) return;
      done = true;
      syncHeaderH();
      fn();
    }
    function run() {
      syncHeaderH();
      var pending = Array.prototype.slice.call(document.images || []).filter(function (img) {
        return !img.complete && img.loading !== "lazy";
      });
      if (!pending.length) {
        requestAnimationFrame(go);
        return;
      }
      Promise.all(
        pending.map(function (img) {
          return new Promise(function (res) {
            img.addEventListener("load", res, { once: true });
            img.addEventListener("error", res, { once: true });
          });
        })
      ).then(function () {
        requestAnimationFrame(go);
      });
      setTimeout(go, 500);
    }
    if (document.readyState === "complete") run();
    else window.addEventListener("load", run);
    setTimeout(go, 800);
  }

  function hashTargetEl() {
    if (!location.hash || location.hash === "#") return null;
    var id = decodeURIComponent(location.hash.slice(1));
    return document.getElementById(id) || document.getElementsByName(id)[0] || null;
  }

  function hashIsOff() {
    var el = hashTargetEl();
    if (!el) return false;
    if (nearTop(el)) return window.scrollY > 2;
    var head = headerEl();
    var bottom = head ? head.getBoundingClientRect().bottom : 0;
    var top = el.getBoundingClientRect().top;
    return top - bottom < -2 || top - bottom > 24;
  }

  function correctHash() {
    if (hashIsOff()) jumpTo(location.hash);
  }

  whenReady(function () {
    if (location.hash && location.hash !== "#") {
      jumpTo(location.hash);
      setTimeout(correctHash, 200);
      setTimeout(correctHash, 700);
    }
  });

  document.addEventListener(
    "click",
    function (e) {
      var a = e.target.closest("a[href]");
      if (!a || a.target === "_blank" || a.hasAttribute("download")) return;
      var u;
      try {
        u = new URL(a.href, location.href);
      } catch (err) {
        return;
      }
      if (u.origin !== location.origin) return;
      var drawer = document.getElementById("drawer");
      var menuOpen =
        document.body.classList.contains("nav-open") ||
        document.querySelector(".nav-menu.is-open") ||
        (drawer && !drawer.hidden);
      if (u.hash && u.hash !== "#" && sameDoc(u)) {
        e.preventDefault();
        afterClose(function () {
          jumpTo(u.hash);
        });
        return;
      }
      if (menuOpen) {
        e.preventDefault();
        afterClose(function () {
          location.href = u.href;
        });
      }
    },
    true
  );
})();
