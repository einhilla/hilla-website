/* Microsoft Clarity.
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
