/* Copyright (c) 2026 Martial Systems LLC. All rights reserved.
   Local behavior only. Does not send, store, or log what a visitor types. */
(function () {
  var statusEls = document.querySelectorAll(".status[data-hours]");
  var el = statusEls[0];
  if (el) {
    var map = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 };
    var spec = {};
    (el.getAttribute("data-hours") || "").split(",").forEach(function (part) {
      var bits = part.split(":");
      spec[bits[0]] = bits[1] || "closed";
    });
    var fmt = new Intl.DateTimeFormat("en-US", {
      timeZone: el.getAttribute("data-tz") || "America/Indiana/Indianapolis",
      weekday: "short",
      hour: "2-digit",
      minute: "2-digit",
      hourCycle: "h23"
    });
    var day = 0;
    var mins = 0;
    fmt.formatToParts(new Date()).forEach(function (p) {
      if (p.type === "weekday") day = map[p.value] || 0;
      if (p.type === "hour") mins += parseInt(p.value, 10) * 60;
      if (p.type === "minute") mins += parseInt(p.value, 10);
    });
    var row = document.querySelector('.hours tr[data-day="' + day + '"]');
    if (row) row.classList.add("is-today");
    var span = spec[String(day)] || "closed";
    var open = false, start = 0, end = 0;
    if (span !== "closed") {
      var ab = span.split("-");
      var a = parseInt(ab[0], 10);
      var b = parseInt(ab[1], 10);
      start = Math.floor(a / 100) * 60 + (a % 100);
      end = Math.floor(b / 100) * 60 + (b % 100);
      open = mins >= start && mins < end;
    }
    function clock(m) {
      var h = Math.floor(m / 60), mm = m % 60, ap = h >= 12 ? "PM" : "AM";
      h = h % 12 || 12;
      return h + ":" + (mm < 10 ? "0" : "") + mm + " " + ap;
    }
    function startOf(d) {
      var s = spec[String(d)];
      if (!s || s === "closed") return null;
      var v = parseInt(s.split("-")[0], 10);
      return Math.floor(v / 100) * 60 + (v % 100);
    }
    var names = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
    var text;
    if (open) {
      text = "Open today until " + clock(end);
    } else if (span !== "closed" && mins < start) {
      text = "Opens today at " + clock(start);
    } else {
      text = "Closed now";
      for (var i = 1; i <= 7; i++) {
        var d = (day + i) % 7, st = startOf(d);
        if (st !== null) { text += " · opens " + (i === 1 ? "tomorrow" : names[d]) + " " + clock(st); break; }
      }
    }
    Array.prototype.forEach.call(statusEls, function (s) {
      s.classList.add(open ? "open" : "closed");
      s.querySelector("b").textContent = text;
    });
  }

  document.querySelectorAll("[data-filter]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var kind = btn.getAttribute("data-filter");
      document.querySelectorAll("[data-filter]").forEach(function (b) {
        b.setAttribute("aria-pressed", b === btn ? "true" : "false");
      });
      document.querySelectorAll("[data-kind]").forEach(function (card) {
        card.hidden = kind !== "all" && card.getAttribute("data-kind") !== kind;
      });
    });
  });

  function clearFields(root) {
    root.querySelectorAll("input, textarea, select").forEach(function (field) {
      if (field.type === "checkbox" || field.type === "radio") field.checked = false;
      else field.value = "";
    });
  }

  var intake = document.getElementById("intake-form");
  if (intake) {
    /* Demo only: no fetch, no XHR, no beacon. Nothing is read out of the fields or kept. */
    intake.addEventListener("submit", function (e) {
      e.preventDefault();
      var err = document.getElementById("intake-err");
      var done = document.getElementById("intake-done");
      var need = ["in-name", "in-sign"].filter(function (id) { return !document.getElementById(id).value.trim(); });
      var ack = document.getElementById("ack");
      if (need.length || !ack.checked) {
        var first = need.length ? document.getElementById(need[0]) : ack;
        err.textContent = need.length
          ? "Add the patient name and a typed signature to try the form. Nothing is sent either way."
          : "Check the notice acknowledgment to try the form. Nothing is sent either way.";
        done.hidden = true;
        first.focus();
        return;
      }
      err.textContent = "";
      clearFields(intake);
      done.hidden = false;
      done.focus();
    });
  }

  var appt = document.getElementById("appt-ui");
  if (appt) {
    document.getElementById("appt-finish").addEventListener("click", function () {
      var err = document.getElementById("appt-err");
      var phone = document.getElementById("appt-phone");
      var picked = appt.querySelector('input[name="visit"]:checked');
      var digits = (phone.value || "").replace(/\D/g, "");
      if (!picked || digits.length < 10) {
        err.textContent = "Choose a visit type and enter a 10-digit phone number. Nothing is sent either way.";
        (picked ? phone : appt.querySelector('input[name="visit"]')).focus();
        return;
      }
      err.textContent = "";
      clearFields(appt);
      var done = document.getElementById("appt-done");
      done.hidden = false;
      done.focus();
    });
  }

})();

/* Carousels: arrows scroll one card; data-auto rotates every 6s, pauses on hover/focus and for reduced motion. */
(function () {
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  document.querySelectorAll(".carousel").forEach(function (c) {
    var track = c.querySelector(".track");
    function step(dir) {
      var slide = track.querySelector(".slide");
      if (!slide) return;
      var w = slide.getBoundingClientRect().width + 14;
      var max = track.scrollWidth - track.clientWidth - 2;
      if (dir > 0 && track.scrollLeft >= max) track.scrollTo({ left: 0 });
      else if (dir < 0 && track.scrollLeft <= 2) track.scrollTo({ left: max + 2 });
      else track.scrollBy({ left: dir * w });
    }
    c.querySelectorAll(".car-btn").forEach(function (b) {
      b.addEventListener("click", function () { step(+b.getAttribute("data-dir")); });
    });
    track.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") { e.preventDefault(); step(1); }
      if (e.key === "ArrowLeft") { e.preventDefault(); step(-1); }
    });
    if (c.hasAttribute("data-auto") && !reduce) {
      var paused = false;
      ["mouseenter", "focusin", "touchstart"].forEach(function (ev) { c.addEventListener(ev, function () { paused = true; }, { passive: true }); });
      ["mouseleave", "focusout"].forEach(function (ev) { c.addEventListener(ev, function () { paused = false; }); });
      setInterval(function () { if (!paused && !document.hidden) step(1); }, 6000);
    }
  });
})();
