# Launch checklist

**How the site goes live:** pushing to GitHub does NOT update ein-law.com. The live site is the `hilla-website` Worker in the contact@danka.co.il Cloudflare account, and only `npx wrangler deploy` (signed in to that account) updates it. Deploy a clean copy of `main` (`git archive`) so untracked files in the folder aren't published. There's also a GitHub-connected `hilla-website` Worker in Hilla's account (Einhilla@gmail.com): it doesn't serve the domain, so its builds always show as "failed".

Tick items off with `[x]` as they're done.

## Privacy page — `privacy.html`

- [ ] Hilla reads the whole page and approves the wording
- [ ] Confirm the privacy contact email (currently `einhilla@gmail.com`)
- [ ] Confirm the tools listed match what's actually installed (Google Analytics, Microsoft Clarity). If a tool is added or removed later, update the page
- [ ] Update "עדכון אחרון" (last updated) to the publish date
- [ ] Optional: have an Israeli privacy lawyer give it a quick look

## Cookie notice — `cookie-notice.js`

- [ ] Hilla approves the notice text
- [ ] On the live site, check it appears on first visit and stays gone after "הבנתי"
- [ ] To see it again while testing: clear site data, or run `localStorage.removeItem('cookieNotice')` in the browser console

## Accessibility page — `accessibility.html`

- [ ] The statement has no contact details for accessibility requests (the coordinator and office sections were removed on 6 Dec 2026). The regulations expect a statement to say how to reach the accessibility coordinator, so confirm with Hilla before launch.
- [ ] Re-check the "הסתייגויות" (limitations) list still matches the site
- [ ] Update "עדכון אחרון" (last updated) to the publish date if the text changes again

## Connect analytics — `analytics.js` and the page heads

- [x] Add the Tag Manager snippet (`GTM-56ZD2X34`) to the `<head>` of every page, as Google supplies it (7 Dec 2026). It's not in `analytics.js`, so it also loads on `localhost`. `tools/build-blog.py` copies it from `blog-dira-mekablan.html`, so keep it there
- [x] GA4 property and web data stream exist: account "Hillae", property "ein-law" (566284244), stream "Ein-law" for https://ein-law.com, Measurement ID `G-LCBD4Y9CGC`. `GTM-56ZD2X34` is that stream's own Google tag (GA → Admin → Data streams → Ein-law → View tag instructions), so the snippet already sends data to GA. There's nothing to add or publish in Tag Manager
- [ ] Don't also add Clarity as a tag in that Google tag: `analytics.js` already loads it
- [x] Create a Clarity project for the live domain
- [x] Paste the Project ID into `CLARITY_ID` (`znc8n2r3rm`, added 7 Dec 2026)
- [x] Clarity masking: the default (Balanced) is enough. The privacy page promises typed text isn't saved, Clarity masks input fields by default, and the site has no form fields anyway (checked 7 Dec 2026). If a contact form is ever added, set Clarity → Settings → Masking to **Strict** (needs admin access to the Clarity project)
- [x] Deployed 7 Dec 2026: the live home page sends data to GA (`G-LCBD4Y9CGC`) and Clarity (`znc8n2r3rm`), checked in a browser
- [ ] Confirm the visit shows up in GA → Reports → Realtime
- [ ] Confirm Clarity shows a recording within ~2 hours
- [x] Contact clicks tracked: `analytics.js` sends `whatsapp_click`, `phone_click` and `email_click` (with `link_location`: header, footer…) to GA and Clarity; checked live 7 Dec 2026
- [ ] Mark them as conversions: GA → Admin → Events (they show up a day after the first click) → turn on "Mark as key event" for each of the three
- [ ] Note: Clarity doesn't load on `localhost`, so test it on the live domain. The Google tag does load locally

## Google search

Already in the code: `robots.txt`, `sitemap.xml`, `llms.txt` (a plain summary for AI assistants), a canonical address, link-preview image and structured data on every page (business, Hilla, each article and its FAQ; written by `tools/seo.py`), and `worker.js`, which sends the old Wix addresses Google has indexed (`/אודות`, `/תחומי-עיסוק`, `/מאמרים`, `/post/…`) to the new pages.

- [x] Go live: www.ein-law.com and ein-law.com serve this site (checked 7 Dec 2026)
- [ ] Cloudflare → ein-law.com → Rules → Redirect Rules: add the "Redirect from root to WWW" template, so `ein-law.com` sends visitors (and Google) to `www.ein-law.com`
- [ ] Check after going live: https://www.ein-law.com/robots.txt and /sitemap.xml open, and https://www.ein-law.com/אודות lands on the About section
- [ ] Google Search Console (search.google.com/search-console): add a **Domain** property for `ein-law.com`; it verifies with a TXT record that Cloudflare can add for you
- [ ] Search Console → Sitemaps: submit `https://www.ein-law.com/sitemap.xml`
- [ ] Search Console → URL inspection: inspect `https://www.ein-law.com/` and click "Request indexing"
- [ ] Google Business Profile (business.google.com): claim or update the listing with the same name, phone and address as the site; this drives the map results for "עורכת דין רמת השרון"
- [ ] After 1–2 weeks: Search Console → Pages shows the new pages indexed, and searching `site:ein-law.com` lists them
- [ ] Each new blog post: `tools/build-blog.py` runs `tools/seo.py`, which updates `sitemap.xml`, `llms.txt` and the page's tags. Add its share image first: `assets/og/<image name>.jpg`, 1200×630 JPG
- [ ] After going live: test the home page and one article in Google's Rich Results Test (search.google.com/test/rich-results)
- [ ] Bing Webmaster Tools (bing.com/webmasters): import the site from Search Console. Bing's index also feeds ChatGPT and Copilot search

## AI search (ChatGPT, Claude, Perplexity, Gemini)

- [ ] Cloudflare → ein-law.com → AI Crawl Control: Cloudflare can block AI crawlers on new domains. Allow the search and user-request bots (OAI-SearchBot, ChatGPT-User, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User), or the site can't be quoted in AI answers. Blocking only the *training* bots (GPTBot, ClaudeBot, Google-Extended) is fine if preferred
- [ ] Check after going live: https://www.ein-law.com/llms.txt opens
- [ ] Link previews: paste https://www.ein-law.com/ into the Facebook Sharing Debugger (developers.facebook.com/tools/debug) and LinkedIn Post Inspector (linkedin.com/post-inspector), and send it in a WhatsApp message, to see the picture card

## Also still open (found in the code)

- [ ] Real WhatsApp number in the footer of every page — replace `972XXXXXXXXX`
- [ ] Footer lead text is still a draft ("אולי משפט קצר בסגנון…")
- [x] Add `og:url` to the blog pages (done; the domain is www.ein-law.com)
- [x] Add `og:image` to the home page and blog pages (`assets/og/`)
- [ ] Optional: give each blog article its own photo (they share one stock photo for now)
