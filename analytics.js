/* Google Tag Manager (which carries Google Analytics) + Microsoft Clarity.
   Nothing loads while an ID is empty, or when the site runs locally, so
   testing doesn't pollute the stats.
   GA4 itself is set up inside the GTM container (a "Google tag" with the
   G-XXXXXXXXXX ID, firing on All Pages), not here. Don't also add Clarity
   in GTM: it already loads below, and twice would double-count.
   What these tools collect is described in privacy.html — keep it in sync. */
(function () {
  var GTM_ID = "GTM-56ZD2X34";     // GTM → Admin → Container ID
  var CLARITY_ID = "znc8n2r3rm";   // Clarity → Settings → Overview

  var host = location.hostname;
  if (!host || host === "localhost" || host === "127.0.0.1" || /\.local(host)?$/.test(host)) return;

  if (GTM_ID) {
    // Google's standard GTM loader: the gtm.js event is what "All Pages" triggers wait for
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.dataLayer.push({ "gtm.start": new Date().getTime(), event: "gtm.js" });
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtm.js?id=" + encodeURIComponent(GTM_ID);
    document.head.appendChild(s);
  }

  if (CLARITY_ID) {
    window.clarity = window.clarity || function () { (window.clarity.q = window.clarity.q || []).push(arguments); };
    var c = document.createElement("script");
    c.async = true;
    c.src = "https://www.clarity.ms/tag/" + encodeURIComponent(CLARITY_ID);
    document.head.appendChild(c);
  }
})();
