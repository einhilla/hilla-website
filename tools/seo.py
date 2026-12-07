# Search engine, AI and link-preview data for every published page.
# Writes, from what is already on the pages:
#   - in each page's <head>, a block between <!-- seo:start --> and <!-- seo:end -->:
#     canonical link, Open Graph / Twitter preview tags and JSON-LD structured data
#   - sitemap.xml and llms.txt at the site root
# Safe to re-run: it replaces its own block. build-blog.py runs it after a rebuild.
# Usage:  python3 tools/seo.py [site folder, default .]
import html, json, os, re, subprocess, sys, datetime

SITE = "https://www.ein-law.com"  # main address; ein-law.com redirects here
NAME = "הלה איינהורן"
OFFICE = "הלה איינהורן, עורכת דין"
JOB = "עורכת דין ומגשרת"
PHONE = "+972-52-222-4786"
EMAIL = "einhilla@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/hilla-einhorn/"
MAPS = "https://www.google.com/maps/search/?api=1&query=%D7%91%D7%9F%20%D7%97%D7%99%D7%99%D7%9D%209%2C%20%D7%A8%D7%9E%D7%AA%20%D7%94%D7%A9%D7%A8%D7%95%D7%9F"
HOME_IMG = ("assets/og/home.jpg", 1200, 620, "הלה איינהורן, עורכת דין ומגשרת")
OG_W, OG_H = 1200, 630  # blog share images (assets/og/<image name>.jpg)
OFFICE_ID, PERSON_ID, SITE_ID = SITE + "/#office", SITE + "/#hilla", SITE + "/#website"

site = sys.argv[1] if len(sys.argv) > 1 else "."
read = lambda p: open(f"{site}/{p}", encoding="utf-8").read()
text = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()
attr = lambda s: html.escape(s, quote=True)
url = lambda page: SITE + "/" + ("" if page == "index.html" else page.removesuffix(".html"))


def first(pattern, s, default=""):
    m = re.search(pattern, s, re.S)
    return text(m.group(1)) if m else default


def changed(page):
    """Last commit date of a page, for the sitemap (today if never committed)."""
    out = subprocess.run(["git", "-C", site, "log", "-1", "--format=%cs", "--", page],
                         capture_output=True, text=True).stdout.strip()
    return out or datetime.date.today().isoformat()


def jsonld(data):
    return json.dumps(data, ensure_ascii=False, indent=1).replace("</", "<\\/")


# Posts, in blog order, from blog-posts.js
posts = [h if h.endswith(".html") else h + ".html"
         for h in re.findall(r'href: "([^"]+)"', read("blog-posts.js"))]
pages = ["index.html", *posts, "accessibility.html", "privacy.html"]

idx = read("index.html")
services = [text(s) for s in re.findall(r'<span class="service__title">(.*?)</span>', idx)]

office = {
    "@type": "LegalService", "@id": OFFICE_ID, "name": OFFICE, "url": SITE + "/",
    "logo": SITE + "/assets/logo.svg", "image": SITE + "/" + HOME_IMG[0],
    "description": first(r'<meta name="description" content="([^"]*)"', idx),
    "telephone": PHONE, "email": EMAIL, "hasMap": MAPS,
    "address": {"@type": "PostalAddress", "streetAddress": "בן חיים 9",
                "addressLocality": "רמת השרון", "addressCountry": "IL"},
    "areaServed": [{"@type": "Place", "name": "השרון"}, {"@type": "Place", "name": "מרכז הארץ"},
                   {"@type": "Country", "name": "ישראל"}],
    "knowsAbout": services, "knowsLanguage": "he", "founder": {"@id": PERSON_ID}, "sameAs": [LINKEDIN],
}
person = {
    "@type": "Person", "@id": PERSON_ID, "name": NAME, "alternateName": "Hilla Einhorn",
    "jobTitle": JOB, "image": SITE + "/assets/about.webp", "url": SITE + "/#about",
    "worksFor": {"@id": OFFICE_ID}, "knowsAbout": services, "sameAs": [LINKEDIN],
}
website = {"@type": "WebSite", "@id": SITE_ID, "name": OFFICE, "url": SITE + "/",
           "inLanguage": "he", "publisher": {"@id": OFFICE_ID}}

summaries = []  # (page, title, description, date) for sitemap.xml and llms.txt
for page in pages:
    doc = read(page)
    head_end = doc.index("</head>")
    title = first(r"<title>(.*?)</title>", doc).removesuffix(" – הלה איינהורן, עורכת דין")
    desc = first(r'<meta name="description" content="([^"]*)"', doc)
    is_post = page in posts
    date = None

    if is_post:
        title = first(r'<h1 class="post__title">(.*?)</h1>', doc, title)
        date = first(r'<time datetime="([^"]+)"', doc) or None
        m = re.search(r'<img class="post__image" src="assets/blog/(.+?)-1600\.webp"[^>]*alt="([^"]*)"', doc)
        img = (f"assets/og/{m.group(1)}.jpg", OG_W, OG_H, html.unescape(m.group(2)))
        faq = [(text(q), text(a)) for q, a in re.findall(
            r'<h3 class="faq__q">(.*?)</h3>.*?<p class="faq__a">(.*?)</p>', doc, re.S)]
        graph = [{
            "@type": "BlogPosting", "@id": url(page) + "#article", "headline": title,
            "description": desc, "image": SITE + "/" + img[0], "inLanguage": "he",
            "datePublished": date, "dateModified": date, "mainEntityOfPage": url(page),
            "author": {"@id": PERSON_ID}, "publisher": {"@id": OFFICE_ID},
            "isPartOf": {"@id": SITE_ID},
        }]
        if faq:
            graph.append({"@type": "FAQPage", "@id": url(page) + "#faq", "inLanguage": "he",
                          "mainEntity": [{"@type": "Question", "name": q,
                                          "acceptedAnswer": {"@type": "Answer", "text": a}}
                                         for q, a in faq]})
        graph += [person, office]
    else:
        img = HOME_IMG
        graph = [{"@type": "WebPage", "@id": url(page), "url": url(page), "name": title,
                  "description": desc, "inLanguage": "he", "isPartOf": {"@id": SITE_ID},
                  "about": {"@id": OFFICE_ID}}]
        graph += [office, person, website] if page == "index.html" else [website]

    if not os.path.exists(f"{site}/{img[0]}"):
        print(f"seo: WARNING {page}: share image {img[0]} is missing (1200×630 JPG)")
    tags = [
        ("link", "canonical", url(page)),
        ("og:type", "article" if is_post else "website"), ("og:locale", "he_IL"),
        ("og:site_name", OFFICE), ("og:title", title), ("og:description", desc),
        ("og:url", url(page)), ("og:image", SITE + "/" + img[0]),
        ("og:image:width", str(img[1])), ("og:image:height", str(img[2])), ("og:image:alt", img[3]),
        ("twitter:card", "summary_large_image"),
    ]
    lines = ["  <!-- seo:start: written by tools/seo.py (edit there). Link previews, search engines and AI tools read this -->"]
    for t in tags:
        if t[0] == "link":
            lines.append(f'  <link rel="{t[1]}" href="{attr(t[2])}">')
        else:
            key = "name" if t[0].startswith("twitter:") else "property"
            lines.append(f'  <meta {key}="{t[0]}" content="{attr(t[1])}">')
    lines.append('  <script type="application/ld+json">\n'
                 + jsonld({"@context": "https://schema.org", "@graph": graph}) + "\n  </script>")
    lines.append("  <!-- seo:end -->\n")
    block = "\n".join(lines)

    # Drop this script's previous block and any hand-written preview tags it now owns
    head = doc[:head_end]
    head = re.sub(r"  <!-- seo:start.*?<!-- seo:end -->\n", "", head, flags=re.S)
    head = re.sub(r"  <!-- Link preview for Facebook.*?-->\n", "", head, flags=re.S)
    head = re.sub(r'  <meta property="og:[^"]*" content="[^"]*">\n', "", head)
    head = re.sub(r'  <link rel="canonical"[^>]*>\n', "", head)
    head = re.sub(r"  <!-- Tells Google who the business is.*?-->\n", "", head, flags=re.S)
    head = re.sub(r'  <script type="application/ld\+json">.*?</script>\n', "", head, flags=re.S)
    # Place it right after the description
    m = re.search(r'  <meta name="description"[^>]*>\n', head)
    at = m.end() if m else head.index("<head>") + len("<head>\n")
    doc = head[:at] + block + head[at:] + doc[head_end:]
    open(f"{site}/{page}", "w", encoding="utf-8").write(doc)
    summaries.append((page, title, desc, date))

# sitemap.xml
entries = "".join(
    f"  <url>\n    <loc>{url(p)}</loc>\n    <lastmod>{d or changed(p)}</lastmod>\n  </url>\n"
    for p, _, _, d in summaries)
open(f"{site}/sitemap.xml", "w", encoding="utf-8").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    "<!-- Every public page, for search engines. Written by tools/seo.py: re-run it after adding a page -->\n"
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + entries + "</urlset>\n")

# llms.txt: a plain summary for AI assistants and agents (https://llmstxt.org)
about = [text(p) for p in re.findall(r'<p class="about__text">(.*?)</p>', idx)]
llms = [f"# {NAME} – {JOB}", "",
        f"> {office['description']}", "",
        "Hilla Einhorn is an Israeli lawyer and mediator in Ramat HaSharon, working in real estate "
        "transactions, urban renewal (representing apartment owners), leases and mediation. "
        "The site is in Hebrew.", "",
        "\n\n".join(about), "",
        "## יצירת קשר", "",
        f"- טלפון: {PHONE}", f"- וואטסאפ: https://wa.me/972522224786", f"- אימייל: {EMAIL}",
        "- כתובת: בן חיים 9, רמת השרון (בתיאום מראש)", f"- לינקדאין: {LINKEDIN}", "",
        "## תחומי עיסוק", "", *[f"- {s}" for s in services], "",
        "## מאמרים", "",
        *[f"- [{t}]({url(p)}): {d}" for p, t, d, _ in summaries if p in posts], "",
        "## עמודים נוספים", "",
        f"- [דף הבית]({url('index.html')})",
        f"- [הצהרת נגישות]({url('accessibility.html')})",
        f"- [מדיניות פרטיות]({url('privacy.html')})", ""]
open(f"{site}/llms.txt", "w", encoding="utf-8").write("\n".join(llms))

print(f"seo: {len(summaries)} pages, sitemap.xml, llms.txt")
