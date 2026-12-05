/* Contact form: validation + mailto handoff. The site never stores or sends mail. */
(function () {
  "use strict";

  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

  var STRINGS = {
    kk: { errName: "contact.form.errName", errEmail: "contact.form.errEmail", errMessage: "contact.form.errMessage", sent: "contact.form.sent", subject: "Хабарлама портфолио сайтынан", bodyName: "Аты: ", bodyEmail: "Пошта: ", bodyMessage: "Хабарлама: " },
    ru: { errName: "contact.form.errName", errEmail: "contact.form.errEmail", errMessage: "contact.form.errMessage", sent: "contact.form.sent", subject: "Сообщение с сайта-портфолио", bodyName: "Имя: ", bodyEmail: "Почта: ", bodyMessage: "Сообщение: " },
    en: { errName: "contact.form.errName", errEmail: "contact.form.errEmail", errMessage: "contact.form.errMessage", sent: "contact.form.sent", subject: "Message from portfolio site", bodyName: "Name: ", bodyEmail: "Email: ", bodyMessage: "Message: " }
  };

  function currentLang() {
    return document.documentElement.lang && STRINGS[document.documentElement.lang]
      ? document.documentElement.lang
      : "en";
  }

  function dict() {
    var translations = window.SITE_TRANSLATIONS || {};
    return translations[currentLang()] || {};
  }

  function msg(key) {
    var d = dict();
    return Object.prototype.hasOwnProperty.call(d, key) ? d[key] : "";
  }

  function setError(field, errorEl, show) {
    errorEl.classList.toggle("show", show);
    field.setAttribute("aria-invalid", show ? "true" : "false");
  }

  function init() {
    var form = document.getElementById("contact-form");
    if (!form) return;

    var fields = {
      name: document.getElementById("cf-name"),
      email: document.getElementById("cf-email"),
      message: document.getElementById("cf-message")
    };
    var errors = {
      name: document.getElementById("cf-name-error"),
      email: document.getElementById("cf-email-error"),
      message: document.getElementById("cf-message-error")
    };
    var status = document.getElementById("cf-status");

    function validate() {
      var ok = true;
      var first = null;

      var nameEmpty = fields.name.value.trim().length === 0;
      setError(fields.name, errors.name, nameEmpty);
      if (nameEmpty) { ok = false; first = first || fields.name; }

      var emailBad = !EMAIL_RE.test(fields.email.value.trim());
      setError(fields.email, errors.email, emailBad);
      if (emailBad) { ok = false; first = first || fields.email; }

      var messageEmpty = fields.message.value.trim().length === 0;
      setError(fields.message, errors.message, messageEmpty);
      if (messageEmpty) { ok = false; first = first || fields.message; }

      if (first) first.focus();
      return ok;
    }

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      status.textContent = "";

      if (!validate()) return;

      var lang = currentLang();
      var s = STRINGS[lang];
      var subject = encodeURIComponent(s.subject);
      var body = encodeURIComponent(
        s.bodyName + fields.name.value.trim() + "\r\n" +
        s.bodyEmail + fields.email.value.trim() + "\r\n\r\n" +
        s.bodyMessage + fields.message.value.trim()
      );

      window.location.href = "mailto:bekksr06@gmail.com?subject=" + subject + "&body=" + body;
      status.textContent = msg(s.sent);
    });

    for (var key in fields) {
      if (Object.prototype.hasOwnProperty.call(fields, key)) {
        fields[key].addEventListener("input", function () {
          setError(this, errors[key], false);
        }.bind(fields[key]));
      }
    }
  }

  document.addEventListener("DOMContentLoaded", init);
})();
