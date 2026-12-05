/* Shared behaviour: mobile menu, reveal-on-scroll, initialisation. */
(function () {
  "use strict";

  function initMenu() {
    var button = document.querySelector('[data-testid="menu"]');
    var nav = document.getElementById("site-nav");
    if (!button || !nav) return;

    function setOpen(open) {
      nav.classList.toggle("open", open);
      button.setAttribute("aria-expanded", open ? "true" : "false");
    }

    button.addEventListener("click", function () {
      setOpen(button.getAttribute("aria-expanded") !== "true");
    });

    button.addEventListener("keydown", function (event) {
      if (event.key === "Escape") {
        setOpen(false);
        button.focus();
      }
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && button.getAttribute("aria-expanded") === "true") {
        setOpen(false);
        button.focus();
      }
    });

    nav.addEventListener("click", function (event) {
      if (event.target.closest("a")) setOpen(false);
    });

    document.addEventListener("click", function (event) {
      if (button.getAttribute("aria-expanded") === "true" && !event.target.closest(".site-header")) {
        setOpen(false);
      }
    });
  }

  function initReveal() {
    var items = document.querySelectorAll(".reveal");
    if (!items.length) return;

    if (!("IntersectionObserver" in window)) {
      for (var i = 0; i < items.length; i++) items[i].classList.add("visible");
      return;
    }

    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("visible");
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.15 });

    for (var j = 0; j < items.length; j++) observer.observe(items[j]);
  }

  document.addEventListener("DOMContentLoaded", function () {
    if (window.BekarysI18n) window.BekarysI18n.init();
    initMenu();
    initReveal();
  });
})();
