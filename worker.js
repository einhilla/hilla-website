// Runs only when no file matches the address (Cloudflare serves the site's files first).
// Sends the old Wix addresses Google still has indexed to the matching new page with a
// permanent (301) redirect, which hands their search ranking over. This lives here, not
// in a _redirects file, because Cloudflare's _redirects never matched the Hebrew ones.
const OLD_PAGES = {
  "/אודות": "/#about",
  "/תחומי-עיסוק": "/#services",
  "/copy-of-תחומי-עיסוק": "/#services",
  "/מאמרים": "/#blog",
  "/post/תקנות-חדשות-דירה-מקבלן-הוכחת-השלמת-בניה-ומסירה": "/blog-dira-mekablan",
};

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    let path;
    try {
      path = decodeURIComponent(url.pathname).replace(/\/+$/, "");
    } catch {
      path = url.pathname;
    }
    const target = OLD_PAGES[path] ||
      (path.startsWith("/post/") || path.startsWith("/blog/") ? "/#blog" : null);
    if (target) return Response.redirect(new URL(target, url.origin).href, 301);
    return env.ASSETS.fetch(request);
  },
};
