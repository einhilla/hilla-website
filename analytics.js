/* Microsoft Clarity, and contact-click events (below).
   Nothing loads while the ID is empty, or when the site runs locally, so
   testing doesn't pollute the stats.
   Google Analytics is NOT here: its Google tag (GTM-56ZD2X34, which is GA4
   stream G-LCBD4Y9CGC) sits in each page's <head>, as Google supplies it. It
   loads on localhost too. Don't also add Clarity to that tag: twice would
   double-count.
   What these tools collect is described in privacy.html — keep it in sync. */
(function () {
  var CLARITY_ID = "znc8n2r3rm";   // Clarity → Settings → Overview

  var host = location.hostname;
  if (!host || host === "localhost" || host === "127.0.0.1" || /\.local(host)?$/.test(host)) return;

  if (CLARITY_ID) {
    window.clarity = window.clarity || function () { (window.clarity.q = window.clarity.q || []).push(arguments); };
    var c = document.createElement("script");
    c.async = true;
    c.src = "https://www.clarity.ms/tag/" + encodeURIComponent(CLARITY_ID);
    document.head.appendChild(c);
  }
})();

/* Contact clicks, sent to Google Analytics (and tagged in Clarity) by name:
     whatsapp_click  a link to Hilla's WhatsApp (wa.me/<number>)
     phone_click     a tel: link
     email_click     a mailto: link with an address
   The blog's "share this post" buttons (wa.me/?text=…, mailto:?subject=…) aren't
   contacts, so they're left out. Each event says where the link was
   (link_location: header, footer, or the id of the section it's in).
   To count them as conversions: Google Analytics → Admin → Events (they appear
   there a day after the first click) → mark each as a key event. */
(function () {
  function kind(href) {
    if (/^https:\/\/wa\.me\/\d/.test(href)) return "whatsapp_click";
    if (/^tel:/.test(href)) return "phone_click";
    if (/^mailto:[^?]/.test(href)) return "email_click";
    return "";
  }
  document.addEventListener("click", function (e) {
    var link = e.target.closest && e.target.closest("a[href]");
    if (!link) return;
    var href = link.getAttribute("href");
    var name = kind(href);
    if (!name) return;
    var where = link.closest("header") ? "header"
      : link.closest("footer.contact, #contact") ? "footer"
      : ((link.closest("[id]") || {}).id || "page");
    if (window.gtag) gtag("event", name, { link_url: href, link_location: where });
    if (window.clarity) clarity("event", name);
  });
})();
