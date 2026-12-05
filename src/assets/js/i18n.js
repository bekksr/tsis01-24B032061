/* Language switching: dictionary -> DOM, <html lang>, title, meta, storage. */
(function () {
  "use strict";

  var STORAGE_KEY = "bekarys-portfolio-lang";
  var VALID = ["kk", "ru", "en"];

  function readStorage() {
    try {
      return localStorage.getItem(STORAGE_KEY);
    } catch (e) {
      return null;
    }
  }

  function writeStorage(code) {
    try {
      localStorage.setItem(STORAGE_KEY, code);
    } catch (e) {
      /* storage blocked: site still works, links carry ?lang= */
    }
  }

  function initialLanguage() {
    var fromUrl = new URLSearchParams(window.location.search).get("lang");
    if (VALID.indexOf(fromUrl) !== -1) return fromUrl;
    var saved = readStorage();
    if (saved && VALID.indexOf(saved) !== -1) return saved;
    return "en";
  }

  function t(dict, key) {
    return Object.prototype.hasOwnProperty.call(dict, key) ? dict[key] : null;
  }

  function applyText(dict) {
    var nodes = document.querySelectorAll("[data-i18n]");
    for (var i = 0; i < nodes.length; i++) {
      var value = t(dict, nodes[i].getAttribute("data-i18n"));
      if (value !== null) nodes[i].textContent = value;
    }

    var attrNodes = document.querySelectorAll("[data-i18n-attr]");
    for (var j = 0; j < attrNodes.length; j++) {
      var node = attrNodes[j];
      var attr = node.getAttribute("data-i18n-attr");
      var key = node.getAttribute("data-i18n-attr-key");
      if (!attr || !key) continue;
      var attrValue = t(dict, key);
      if (attrValue !== null) node.setAttribute(attr, attrValue);
    }
  }

  function applyMeta(dict, code) {
    document.documentElement.lang = code;

    var page = document.documentElement.getAttribute("data-page");
    var title = t(dict, page + ".title");
    if (title) document.title = title;

    var meta = document.querySelector('meta[name="description"]');
    var description = t(dict, page + ".description");
    if (meta && description) meta.setAttribute("content", description);
  }

  function markActiveButtons(code) {
    var buttons = document.querySelectorAll("[data-lang-btn]");
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].setAttribute("aria-pressed", buttons[i].getAttribute("data-lang-btn") === code ? "true" : "false");
    }
  }

  function appendLangToLinks(code) {
    if (readStorage() !== null) return; // storage works: pages read the saved value
    var links = document.querySelectorAll('a[href$=".html"]');
    for (var i = 0; i < links.length; i++) {
      var link = links[i];
      if (/^https?:/i.test(link.getAttribute("href"))) continue;
      var url = new URL(link.getAttribute("href"), window.location.href);
      url.searchParams.set("lang", code);
      link.setAttribute("href", url.pathname + "?" + url.searchParams.toString());
    }
  }

  function setLanguage(code, options) {
    options = options || {};
    var dict = window.SITE_TRANSLATIONS && window.SITE_TRANSLATIONS[code];
    if (!dict) return;

    applyText(dict);
    applyMeta(dict, code);
    markActiveButtons(code);
    if (!options.skipSave) writeStorage(code);
    try {
      var u = new URL(window.location.href);
      u.searchParams.set("lang", code);
      window.history.replaceState(null, "", u.pathname + u.search + u.hash);
    } catch (e) { /* e.g. file:// previews */ }
    appendLangToLinks(code);
  }

  function init() {
    var code = initialLanguage();
    setLanguage(code, { skipSave: !readStorage() });

    var buttons = document.querySelectorAll("[data-lang-btn]");
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].addEventListener("click", function () {
        setLanguage(this.getAttribute("data-lang-btn"));
      });
    }
  }

  window.BekarysI18n = { init: init, setLanguage: setLanguage };
})();
