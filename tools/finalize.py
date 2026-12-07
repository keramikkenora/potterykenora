"""Post-process the built site: unified SEO <head>, JSON-LD graph, asset versioning, minify, sitemap, headers."""
import sys, re, os, json, hashlib, html, datetime
sys.path.insert(0, '/home/claude/build')
from posts_content import POSTS, FAQ

SITE = sys.argv[1]
BASE = 'https://potterykenora.com'
TODAY = datetime.date.today().isoformat()

def rd(p): return open(os.path.join(SITE, p), encoding='utf-8').read()
def wr(p, s): open(os.path.join(SITE, p), 'w', encoding='utf-8').write(s)

# ---------- minify css / js and version them ----------
def min_css(c):
    c = re.sub(r'/\*.*?\*/', '', c, flags=re.S)
    c = re.sub(r'\s+', ' ', c)
    c = re.sub(r'\s*([{};,>])\s*', r'\1', c)
    c = re.sub(r':\s+', ':', c)
    return c.replace(';}', '}').strip()

css_src = rd('styles.css')
css_min = min_css(css_src)
wr('styles.min.css', css_min)
js_src = rd('site.js')
js_min = '\n'.join(l.strip() for l in re.sub(r'/\*.*?\*/', '', js_src, flags=re.S).split('\n') if l.strip() and not l.strip().startswith('//'))
wr('site.min.js', js_min)
V_CSS = hashlib.md5(css_min.encode()).hexdigest()[:8]
V_JS = hashlib.md5(js_min.encode()).hexdigest()[:8]

# ---------- structured data ----------
ORG = {
  "@type": ["Organization", "LocalBusiness"],
  "@id": BASE + "/#business",
  "name": "Keramik",
  "alternateName": ["Keramik Pottery Studio", "Pottery Kenora", "Keramik Kenora"],
  "description": "Keramik is a pottery studio in Kenora, Ontario, opening in 2028 with wheel and hand-building classes, summer workshops, kids' clay camps, private parties and handmade pottery.",
  "url": BASE + "/",
  "email": "hello@potterykenora.com",
  "logo": {"@type": "ImageObject", "url": BASE + "/icon-512.png", "width": 512, "height": 512},
  "image": BASE + "/og.jpg",
  "founder": {"@type": "Person", "name": "Cheryl Beilner"},
  "foundingLocation": {"@type": "Place", "name": "Kenora, Ontario"},
  "address": {"@type": "PostalAddress", "addressLocality": "Kenora", "addressRegion": "ON", "addressCountry": "CA"},
  "areaServed": [{"@type": "City", "name": n} for n in ["Kenora", "Keewatin", "Jaffray Melick", "Sioux Narrows", "Minaki"]] + [{"@type": "Place", "name": "Lake of the Woods"}],
  "knowsAbout": ["Pottery", "Ceramics", "Wheel throwing", "Hand-building", "Glazing", "Pottery classes for beginners", "Kids' pottery camps"],
  "makesOffer": [
    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Wheel and hand-building pottery courses", "description": "Six-week pottery courses in small groups. Beginners welcome."}},
    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Summer pottery workshops", "description": "Two hours on the wheel and a mug to take home."}},
    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Kids' clay camps", "description": "Half-day summer camp weeks of pinch pots, coil pots and hand-building."}},
    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Pottery parties and team days", "description": "Birthdays, showers and workplace sessions in the studio."}},
  ],
  "sameAs": ["https://instagram.com/potterykenora"],
}
WEBSITE = {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/", "name": "Keramik", "alternateName": "Keramik Pottery Kenora", "publisher": {"@id": BASE + "/#business"}, "inLanguage": "en-CA"}

def crumbs(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(items)]}

def webpage(path, name, desc, extra=None):
    d = {"@type": "WebPage", "@id": BASE + path + "#webpage", "url": BASE + path, "name": name, "description": desc,
         "isPartOf": {"@id": BASE + "/#website"}, "about": {"@id": BASE + "/#business"}, "inLanguage": "en-CA",
         "primaryImageOfPage": {"@type": "ImageObject", "url": BASE + "/og.jpg"}}
    if extra: d.update(extra)
    return d

PAGES = {}
home_desc = "Keramik is a new pottery studio in Kenora, Ontario, opening in 2028. Wheel and hand-building classes, summer workshops, kids' clay camps and pottery parties. Join the list for first pick of dates."
PAGES['index.html'] = dict(path='/', title="Keramik — Pottery Studio & Pottery Classes in Kenora, Ontario",
    desc=home_desc, og="Keramik — a pottery studio for Kenora, opening in 2028",
    graph=[ORG, WEBSITE, webpage('/', 'Keramik — Pottery Studio & Pottery Classes in Kenora, Ontario', home_desc),
           {"@type": "FAQPage", "@id": BASE + "/#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}])
blog_desc = "The Keramik studio diary: beginner pottery guides, how handmade pottery is made, glaze tests and studio news from a new pottery studio in Kenora, Ontario."
PAGES['blog/index.html'] = dict(path='/blog/', title="Studio Diary — Pottery Guides & Studio News | Keramik Kenora",
    desc=blog_desc, og="Keramik studio diary — pottery in Kenora",
    graph=[ORG, WEBSITE, {"@type": "Blog", "@id": BASE + "/blog/#blog", "name": "Keramik Studio Diary", "url": BASE + "/blog/", "description": blog_desc, "publisher": {"@id": BASE + "/#business"}, "inLanguage": "en-CA",
            "blogPost": [{"@type": "BlogPosting", "headline": p['title'], "url": BASE + "/blog/" + p['slug'], "datePublished": p['date']} for p in POSTS]},
           crumbs([("Home", "/"), ("Studio diary", "/blog/")])])
for p in POSTS:
    words = len(re.sub('<[^>]+>', ' ', p['body']).split())
    PAGES['blog/' + p['slug'] + '.html'] = dict(path='/blog/' + p['slug'], title=p['seo_title'], desc=p['desc'], og=p['title'], type='article', date=p['date'], **({'ogimg': '/img/og-' + p['slug'] + '.jpg', 'ogalt': p['title']} if p.get('photo') else {}),
        graph=[ORG, WEBSITE, {"@type": "BlogPosting", "@id": BASE + "/blog/" + p['slug'] + "#article", "headline": p['title'], "description": p['desc'],
               "url": BASE + "/blog/" + p['slug'], "mainEntityOfPage": BASE + "/blog/" + p['slug'], "datePublished": p['date'], "dateModified": p['date'],
               "author": {"@type": "Organization", "name": "Keramik", "url": BASE + "/"}, "publisher": {"@id": BASE + "/#business"},
               "image": BASE + ('/img/og-' + p['slug'] + '.jpg' if p.get('photo') else '/og.jpg'), "articleSection": p['tag'], "wordCount": words, "inLanguage": "en-CA", "isPartOf": {"@id": BASE + "/blog/#blog"}},
               crumbs([("Home", "/"), ("Studio diary", "/blog/"), (p['title'], "/blog/" + p['slug'])])])
shop_desc = "Handmade pottery from Kenora, Ontario: mugs, tumblers, serving bowls, plates, bud vases and ring dishes from Keramik. The first small batch arrives in 2027. Get notified first."
PAGES['shop.html'] = dict(path='/shop', title="Handmade Pottery Shop — Mugs, Bowls & Plates | Keramik Kenora",
    desc=shop_desc, og="Handmade pottery from Kenora — first batch 2027",
    graph=[ORG, WEBSITE, webpage('/shop', 'Handmade Pottery Shop | Keramik Kenora', shop_desc),
           {"@type": "ItemList", "name": "Keramik first batch (2027)", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n} for i, n in enumerate(["Lake mug", "Dock-day tumbler", "Cottage serving bowl", "Pine & water plates", "Wildflower bud vase", "Ring dish"])]},
           crumbs([("Home", "/"), ("Shop", "/shop")])])
PAGES['thanks.html'] = dict(path='/thanks', title="Thank you — Keramik", desc="You're on the Keramik list.", og="Thank you", noindex=True, graph=None)
PAGES['404.html'] = dict(path='/404', title="Page not found — Keramik", desc="This page could not be found.", og="Page not found", noindex=True, graph=None)

def head_html(cfg):
    t = html.escape(cfg['title'], quote=False); d = html.escape(cfg['desc']); og = html.escape(cfg['og'])
    url = BASE + cfg['path']
    parts = [
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f'<title>{t}</title>',
        f'<meta name="description" content="{d}">',
        '<meta name="robots" content="' + ('noindex, follow' if cfg.get('noindex') else 'index, follow, max-image-preview:large, max-snippet:-1') + '">',
    ]
    if not cfg.get('noindex'):
        parts.append(f'<link rel="canonical" href="{url}">')
    parts += [
        '<link rel="preload" href="/fonts/bricolage.woff2" as="font" type="font/woff2" crossorigin>',
        f'<link rel="stylesheet" href="/styles.min.css?v={V_CSS}">',
        '<meta name="theme-color" content="#0B4F5C">',
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml">',
        '<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">',
        '<link rel="apple-touch-icon" href="/apple-touch-icon.png">',
        '<link rel="manifest" href="/site.webmanifest">',
        '<meta name="geo.region" content="CA-ON">',
        '<meta name="geo.placename" content="Kenora">',
        f'<meta property="og:type" content="{cfg.get("type", "website")}">',
        '<meta property="og:site_name" content="Keramik">',
        f'<meta property="og:title" content="{og}">',
        f'<meta property="og:description" content="{d}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{BASE}{cfg.get("ogimg","/og.jpg")}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{cfg.get("ogalt","Keramik — a pottery studio for Kenora, opening in 2028")}">',
        '<meta property="og:locale" content="en_CA">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{og}">',
        f'<meta name="twitter:description" content="{d}">',
        f'<meta name="twitter:image" content="{BASE}{cfg.get("ogimg","/og.jpg")}">',
    ]
    if cfg.get('type') == 'article':
        parts.append(f'<meta property="article:published_time" content="{cfg["date"]}">')
    if cfg.get('graph'):
        parts.append('<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": cfg['graph']}, ensure_ascii=False, separators=(',', ':')) + '</script>')
    return '\n'.join(parts)

def min_html(s):
    # keep <pre>/<textarea> untouched (none used); collapse whitespace between tags
    s = re.sub(r'>\s+<', '><', s)
    s = re.sub(r'\n\s*', '\n', s)
    return s.strip() + '\n'

for f, cfg in PAGES.items():
    s = rd(f)
    old_head = re.search(r'<head>(.*?)</head>', s, flags=re.S).group(1)
    keep = ''.join(re.findall(r'<style>.*?</style>', old_head, flags=re.S))
    s = re.sub(r'<head>.*?</head>', lambda m: '<head>\n' + head_html(cfg) + ('\n' + keep if keep else '') + '\n</head>', s, count=1, flags=re.S)
    s = re.sub(r'<script src="/site(\.min)?\.js[^"]*" defer></script>', f'<script src="/site.min.js?v={V_JS}" defer></script>', s)
    wr(f, min_html(s))

# ---------- sitemap ----------
urls = [('/', '1.0', 'weekly'), ('/blog/', '0.8', 'weekly'), ('/shop', '0.8', 'monthly')] + [('/blog/' + p['slug'], '0.7', 'monthly') for p in POSTS]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
    f'  <url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod><changefreq>{c}</changefreq><priority>{pr}</priority></url>\n' for u, pr, c in urls) + '</urlset>\n'
wr('sitemap.xml', sm)
wr('robots.txt', f'User-agent: *\nAllow: /\nDisallow: /thanks\n\nSitemap: {BASE}/sitemap.xml\n')

# ---------- headers: caching + security ----------
wr('_headers', '''/*
  Access-Control-Allow-Origin: https://app.netlify.com
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
/fonts/*
  Cache-Control: public, max-age=31536000, immutable
/styles.min.css
  Cache-Control: public, max-age=31536000, immutable
/site.min.js
  Cache-Control: public, max-age=31536000, immutable
/og.jpg
  Cache-Control: public, max-age=604800
/img/*
  Cache-Control: public, max-age=2592000
''')
# ---------- web manifest ----------
wr('site.webmanifest', json.dumps({"name": "Keramik — Pottery Studio Kenora", "short_name": "Keramik", "start_url": "/", "display": "browser",
    "background_color": "#0B4F5C", "theme_color": "#0B4F5C",
    "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=1))
print('css', V_CSS, len(css_min), 'js', V_JS, len(js_min))
