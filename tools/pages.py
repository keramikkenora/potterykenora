import sys
sys.path.insert(0,'/home/claude/build')
from header import header
OUT=sys.argv[1]
FONT='<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,200..800&display=swap">'
def head(path,title,desc,ogt):
    return f'''<!doctype html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://potterykenora.com{path}">
<meta name="theme-color" content="#0B4F5C">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Keramik">
<meta property="og:title" content="{ogt}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://potterykenora.com{path}">
<meta property="og:image" content="https://potterykenora.com/og.jpg">
<meta property="og:locale" content="en_CA">
<meta name="twitter:card" content="summary_large_image">
{FONT}
<link rel="stylesheet" href="/styles.css">
'''
def nav(cur):
    a=lambda href,label,key: f'<a href="{href}"'+(' aria-current="page"' if key==cur else '')+f'>{label}</a>'
    return f'''<header class="wrap">
<a href="/" class="brand" aria-label="Keramik home">Keramik</a>
<nav aria-label="Main">
{a("/#classes","Classes","classes")}
{a("/blog","Studio diary","blog")}
{a("/shop","Shop","shop")}
<a href="#join-footer" class="pill">Join the list</a>
</nav>
</header>'''
GLAZE='''<div class="glaze short" aria-hidden="true">
<svg viewBox="0 0 2880 300" preserveAspectRatio="xMidYMin slice"><g class="glaze-g" fill="#0B4F5C"></g></svg>
</div>'''
def signup(name,idv,label,button,success,extra='',source='page'):
    return f'''<form class="signup" id="{idv}"{' data-picker' if name=='waitlist' else ''} name="{name}" method="POST" action="/thanks" data-netlify="true" netlify-honeypot="company" data-success="{success}">
<input type="hidden" name="form-name" value="{name}">
<input type="hidden" name="source" value="{source}">
<p class="hp"><label>Leave this empty <input name="company" tabindex="-1" autocomplete="off"></label></p>
<label class="l" for="{idv}-email">{label}</label>
<div class="row">
<input id="{idv}-email" name="email" type="email" autocomplete="email" required placeholder="you@example.com">
<button type="submit">{button}</button>
</div>
{extra}<p class="consent">By joining, you agree to get emails from Keramik. Unsubscribe anytime.</p>
<p class="msg" role="status" aria-live="polite"></p>
</form>'''
FOOT_JOIN=lambda title,text,show=True: (f'''<section class="join" aria-labelledby="join-title">
<div class="inner">
<h2 id="join-title">{title}</h2>
<p style="margin:0;font-size:19px;line-height:1.55;color:#CFE0E0;max-width:30em">{text}</p>
{signup("waitlist","join-footer","Email address","Join the list","You're on the list! A welcome note is on its way to your inbox.",'<input type="hidden" name="interests" value="">\n',"footer")}
</div>
''' if show else '<section class="join">\n')+f'''<footer class="wrap">
<div class="links">
<a href="/">Home</a>
<a href="/blog/">Studio diary</a>
<a href="/shop">Shop</a>
<a href="mailto:hello@potterykenora.com">hello@potterykenora.com</a>
<a href="https://instagram.com/potterykenora" rel="noopener">Instagram</a>
</div>
<div class="meta">
<p>Keramik is in Kenora, on Treaty #3 territory, the traditional lands of the Anishinaabe and Métis.</p>
<p>© 2026 Keramik</p>
</div>
</footer>
</section>
</main>
<form name="interests" data-netlify="true" hidden><input type="hidden" name="form-name" value="interests"><input name="email"><input name="interests"><input name="source"></form>
<script src="/site.js" defer></script>
</body>
</html>
'''
def svgbox(vb,body): return f'<svg viewBox="{vb}" preserveAspectRatio="xMidYMid slice">{body}</svg>'
# ---------- illustrations ----------
WHEEL='<rect width="400" height="250" fill="#0B4F5C"/><ellipse cx="200" cy="180" rx="170" ry="38" fill="#4E8794"/><ellipse cx="200" cy="176" rx="120" ry="24" fill="#CFE0E0"/><path d="M150 176 C146 142 160 116 186 106 H214 C240 116 254 142 250 176 Z" fill="#A9472B"/><path d="M160 140 Q200 146 240 140 M154 158 Q200 164 246 158" fill="none" stroke="#C4603C" stroke-width="3"/><g fill="none" stroke="#F2B33D" stroke-width="4" stroke-linecap="round"><path d="M40 176 Q22 194 46 210"/><path d="M360 210 Q378 194 354 176"/></g>'
TILES='<rect width="400" height="250" fill="#A8C5B4"/><g>'+''.join(f'<rect x="{50+i%4*80}" y="{38+i//4*90}" width="66" height="76" rx="9" fill="{c}"/>' for i,c in enumerate(['#0B4F5C','#4E8794','#2E6B4F','#CFE0E0','#1F3D2E','#F2B33D','#5F8C9A','#A9472B']))+'</g>'
RAIN='<rect width="400" height="250" fill="#E8C3AE"/><path d="M0 150 Q100 136 200 148 T400 142 V250 H0 Z" fill="#0B4F5C"/><path d="M0 180 Q110 168 210 182 T400 176" fill="none" stroke="#4E8794" stroke-width="3"/><path d="M38 150 L60 84 L82 150 Z M70 150 L95 66 L120 150 Z M312 146 L334 80 L356 146 Z" fill="#2A1C15" opacity=".8"/><g stroke="#5A4A40" stroke-width="2" stroke-linecap="round" opacity=".55">'+''.join(f'<path d="M{x} {y} l-9 26"/>' for x,y in [(50,12),(110,30),(170,8),(230,36),(290,14),(360,30),(140,74),(260,80)])+'</g>'
KILN='<rect width="400" height="250" fill="#2A1C15"/><rect x="120" y="50" width="160" height="170" rx="14" fill="#5A4A40"/><rect x="138" y="70" width="124" height="130" rx="8" fill="#F2B33D"/><rect x="138" y="70" width="124" height="130" rx="8" fill="#A9472B" opacity=".55"/><path d="M160 200 C156 176 166 160 180 154 H196 C210 160 220 176 216 200 Z M222 200 C220 184 226 174 236 170 H246 C256 174 260 184 258 200 Z" fill="#2A1C15" opacity=".75"/><circle cx="300" cy="60" r="6" fill="#F2B33D"/>'
CLASS='<rect width="400" height="250" fill="#DDD3C6"/><rect x="0" y="170" width="400" height="80" fill="#C4B7A6"/>'+''.join(f'<ellipse cx="{x}" cy="176" rx="46" ry="10" fill="#9E8F80"/><path d="M{x-24} 176 C{x-28} 152 {x-18} 136 {x-6} 130 H{x+6} C{x+18} 136 {x+28} 152 {x+24} 176 Z" fill="{c}"/>' for x,c in [(80,'#A9472B'),(200,'#0B4F5C'),(320,'#F2B33D')])
MAP='<rect width="400" height="250" fill="#0B4F5C"/><path d="M40 60 Q90 30 150 60 T260 50 Q330 40 360 90 Q380 150 320 180 Q260 210 200 190 Q130 220 80 190 Q30 160 40 60 Z" fill="#4E8794"/><path d="M110 100 Q140 80 170 104 Q150 130 120 124 Z M230 120 Q260 100 290 126 Q270 150 240 144 Z" fill="#A8C5B4"/><circle cx="200" cy="96" r="12" fill="#F2B33D"/><path d="M200 84 V64" stroke="#F2B33D" stroke-width="4"/>'
def pot(bg,body,glaze,extra=''):
    return f'<rect width="300" height="300" fill="{bg}"/><ellipse cx="150" cy="248" rx="96" ry="12" fill="#2A1C15" opacity=".12"/>{body.format(g=glaze)}{extra}'
MUG=pot('#A8C5B4','<path d="M96 110 H196 V226 Q196 246 176 246 H116 Q96 246 96 226 Z" fill="{g}"/><path d="M196 140 Q236 140 236 176 Q236 210 196 210" fill="none" stroke="{g}" stroke-width="16"/><path d="M96 110 H196 V150 Q180 160 166 148 Q150 168 134 150 Q116 164 96 150 Z" fill="#0B4F5C"/><rect x="104" y="114" width="12" height="120" rx="6" fill="#fff" opacity=".18"/>','#A9472B')
TUMBLER=pot('#E8C3AE','<path d="M108 96 H192 L184 240 Q183 248 175 248 H125 Q117 248 116 240 Z" fill="{g}"/><path d="M108 96 H192 L189 140 Q172 152 160 138 Q146 156 132 140 Q120 150 111 140 Z" fill="#F2B33D"/>','#0B4F5C')
BOWL=pot('#0B4F5C','<ellipse cx="150" cy="140" rx="112" ry="26" fill="#7A3019"/><path d="M38 140 Q46 236 150 240 Q254 236 262 140 Z" fill="{g}"/><path d="M38 140 Q46 176 70 196 Q90 180 104 198 Q128 182 150 200 Q176 182 196 198 Q214 180 232 196 Q256 176 262 140 Z" fill="#4E8794"/>','#A9472B')
PLATES=pot('#F2B33D','<ellipse cx="150" cy="200" rx="118" ry="36" fill="#DDD3C6"/><ellipse cx="150" cy="186" rx="118" ry="36" fill="{g}"/><ellipse cx="150" cy="182" rx="82" ry="22" fill="#4E8794"/><ellipse cx="150" cy="172" rx="118" ry="36" fill="none" stroke="#fff" stroke-opacity=".25" stroke-width="3"/>','#0B4F5C')
VASE=pot('#DDD3C6','<path d="M134 70 H166 Q162 96 172 116 Q206 160 196 210 Q190 244 150 246 Q110 244 104 210 Q94 160 128 116 Q138 96 134 70 Z" fill="{g}"/><path d="M134 70 H166 Q162 96 172 116 Q156 128 150 116 Q142 130 128 116 Q138 96 134 70 Z" fill="#2E6B4F"/><path d="M150 70 V30 M150 44 Q170 30 182 36 M150 54 Q132 40 120 46" stroke="#2E6B4F" stroke-width="5" fill="none" stroke-linecap="round"/>','#F4F3EF')
DISH=pot('#A9472B','<ellipse cx="150" cy="190" rx="100" ry="40" fill="#7A3019"/><ellipse cx="150" cy="178" rx="100" ry="40" fill="{g}"/><ellipse cx="150" cy="174" rx="70" ry="24" fill="#CFE0E0"/><circle cx="130" cy="172" r="12" fill="none" stroke="#F2B33D" stroke-width="5"/><circle cx="172" cy="178" r="9" fill="none" stroke="#F2B33D" stroke-width="5"/>','#F4F3EF')

# ---------- BLOG ----------
import os, datetime
from posts_content import POSTS
ILL={'WHEEL':WHEEL,'TILES':TILES,'RAIN':RAIN,'CLASS':CLASS,'KILN':KILN,'MAP':MAP}
published={p_['slug']:p_ for p_ in POSTS}
posts=[
 ('PHOTO','Studio','The first pieces: a lantern, a few bowls and a tiny espresso cup','A pierced lantern, a few bowls and an espresso cup the size of a thumb, all waiting for the kiln.','first-pieces'),
 ('CLASS','Classes','Your first pottery class: what to expect and what to wear','A simple guide for total beginners, from what to wear to why your pot takes weeks to come home.','first-pottery-class'),
 ('WHEEL','Studio','From clay to cup: how a handmade mug is made','Wedging, throwing, trimming, glazing and firing, step by step.','how-a-mug-is-made'),
 ('TILES','Glaze','Lake of the Woods in glaze: testing the colours of water and pine','Glaze test tiles chasing the greens and blues of the lake.',None),
 ('RAIN','Kenora','Rainy day in Kenora: what to do when the lake says no','Indoor ideas for cottage weeks when the weather turns.',None),
 ('KILN','Studio','Building a studio from scratch: the kiln goes in','Choosing a kiln, wiring it in and the first test firing.',None),
 ('MAP','Kenora','Handmade around Lake of the Woods','Local markets, makers and spots worth visiting, from Kenora to Sioux Narrows.',None),
]
def card(il,tag,t,d,slug):
    if slug:
        pp=published[slug]
        if pp.get('photo'):
            ph=pp['photo']
            picin=(f'<picture><source type="image/webp" srcset="/img/{ph}-640.webp 640w, /img/{ph}-1080.webp 1080w" sizes="(max-width: 760px) 100vw, 33vw">'
                   f'<img src="/img/{ph}-640.jpg" width="640" height="800" loading="lazy" decoding="async" alt=""></picture>')
        else:
            picin=svgbox("0 0 400 250",ILL[il])
        return f"""<article class="post live">
<a class="pic" href="/blog/{slug}" tabindex="-1" aria-hidden="true">{picin}</a>
<div class="meta"><span class="tag-chip">{tag}</span><span class="tag-chip">· {pp['read']} min read</span></div>
<h3 style="font-size:24px;line-height:1.18;letter-spacing:-.01em"><a href="/blog/{slug}">{t}</a></h3>
<p>{d}</p>
<a class="readmore" href="/blog/{slug}">Read the post →<span class="sr"> ({t})</span></a>
</article>
"""
    return f"""<article class="post">
<div class="pic" aria-hidden="true">{svgbox("0 0 400 250",ILL[il])}</div>
<div class="meta"><span class="soon">Coming soon</span><span class="tag-chip">{tag}</span></div>
<h3 style="font-size:24px;line-height:1.18;letter-spacing:-.01em">{t}</h3>
<p>{d}</p>
</article>
"""
cards=''.join(card(*x) for x in posts)
FJ=FOOT_JOIN('Be first at the <span class="sq">wheel</span>','Opening news, first class dates and early booking for summer workshops. One email a month.')
blog=(head('/blog/','Studio Diary — Keramik Pottery Studio, Kenora','Follow Keramik, a new pottery studio in Kenora, Ontario. Beginner pottery guides, studio news, glaze tests and things to do around Lake of the Woods.','Keramik studio diary — pottery in Kenora')
+'</head>\n<body>\n<a class="skip" href="#main">Skip to content</a>\n'+header('blog')+f"""
<main id="main">
<section class="hero">
<div class="wrap page-hero">
<div class="intro">
<h1><span class="hero-kicker">Pottery blog · Kenora, Ontario</span>Studio diary</h1>
<p class="lead">Cheryl is building Keramik in the open. Beginner guides, glaze tests and studio news, from the first kiln load to the pieces on your table.</p>
</div>
{signup("diary","diary-form","Get new posts by email","Subscribe","Subscribed! New diary posts will land in your inbox.",source="blog-hero")}
</div>
</section>
{GLAZE}
<section class="wrap blog-list" aria-labelledby="posts-title">
<div class="section-head">
<h2 class="big" id="posts-title">Latest from the <span class="sq">studio</span></h2>
<p class="sub">New posts every month. Subscribe above and they'll come straight to you.</p>
</div>
<div class="blog-grid">
{cards}</div>
</section>
"""+FJ)
os.makedirs(OUT+'/blog',exist_ok=True)
open(OUT+'/blog/index.html','w').write(blog)

for pp in POSTS:
    others=[x for x in posts if x[4] and x[4]!=pp['slug']]+[x for x in posts if not x[4]]
    more=''.join(card(*x) for x in others[:2])
    nice=datetime.date.fromisoformat(pp['date']).strftime('%B %-d, %Y')
    page=(head('/blog/'+pp['slug'],pp['seo_title'],pp['desc'],pp['title'])
    +'</head>\n<body>\n<a class="skip" href="#main">Skip to content</a>\n'+header('blog')+f"""
<main id="main">
<article class="article">
<section class="hero">
<div class="wrap post-hero">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><a href="/blog/">Studio diary</a><span aria-hidden="true">/</span><span aria-current="page">{pp['tag']}</span></nav>
<h1>{pp['title']}</h1>
<p class="lead">{pp['lead']}</p>
<p class="post-meta"><span>By Keramik</span><span aria-hidden="true">·</span><time datetime="{pp['date']}">{nice}</time><span aria-hidden="true">·</span><span>{pp['read']} min read</span></p>
</div>
</section>
{GLAZE}
<div class="wrap prose-wrap">
{'' if pp.get('photo') else '<figure class="post-fig" aria-hidden="true">'+svgbox("0 0 400 250",ILL[pp['il']])+'</figure>'}
<div class="prose">
{pp['body']}
</div>
<aside class="post-cta" aria-labelledby="cta-{pp['slug']}">
<h2 id="cta-{pp['slug']}">Get the next post in your inbox</h2>
<p>Beginner guides, glaze tests and studio news from Kenora. One email a month.</p>
{signup("diary","diary-"+pp['slug'],"Email address","Subscribe","Subscribed! New diary posts will land in your inbox.",source="post-"+pp['slug'])}
</aside>
</div>
</article>
<section class="wrap blog-list more-posts" aria-labelledby="more-title">
<div class="section-head"><h2 class="big" id="more-title">More from the <span class="sq">diary</span></h2><a href="/blog/" class="pill dark">All posts</a></div>
<div class="blog-grid">
{more}</div>
</section>
"""+FJ)
    open(OUT+'/blog/'+pp['slug']+'.html','w').write(page)


# ---------- SHOP ----------
prods=[
 (MUG,'Lake mug','An everyday mug with a pine-green glaze running over red clay. Sized for the first coffee on the dock.'),
 (TUMBLER,'Dock-day tumbler','No handle, easy to stack, made for lemonade on the deck and evening drinks by the water.'),
 (BOWL,'Cottage serving bowl','A wide bowl for salads, berries and anything shared at the long table.'),
 (PLATES,'Pine & water plates','Dinner plates in the deep blues and greens of Lake of the Woods.'),
 (VASE,'Wildflower bud vase','A small vase for a handful of fireweed, lupins or whatever the ditch is offering.'),
 (DISH,'Ring dish','A little dish by the sink for rings, keys and the things you take off before the lake.'),
]
pcards=''.join(f'''<article class="product">
<div class="pic" aria-hidden="true">{svgbox("0 0 300 300",il)}</div>
<div class="body">
<span class="soon">First batch 2027</span>
<h3>{n}</h3>
<p>{d}</p>
<div class="row2"><span class="price">Price at launch</span><a href="#shop-form" class="btn-ghost" data-product="{n}">Notify me</a></div>
</div>
</article>
''' for il,n,d in prods)
boxes=''.join(f'<label><input type="checkbox" name="products" value="{n}"> {n}</label>\n' for _,n,_ in prods)
shop_extra=f'''<fieldset>
<legend>Tap the pieces you'd like (optional)</legend>
<div class="chips">
{boxes}<label><input type="checkbox" name="products" value="Custom order"> Custom order</label>
</div>
</fieldset>
<p class="fine">We'll email you when the first batch is ready, before it goes on sale anywhere else.</p>
'''
shop=head('/shop','Shop Handmade Pottery — Keramik, Kenora, Ontario','Handmade mugs, bowls, plates and vases from Keramik, a new pottery studio in Kenora, Ontario. The first small batch arrives in 2027. Get notified before anyone else.','Handmade pottery from Kenora — first batch 2027')+'''</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''+header('shop','#shop-form','Get notified')+'''
<main id="main">
<section class="hero">
<div class="wrap page-hero">
<div class="intro">
<h1>Shop</h1>
<p class="lead">Handmade pieces for the cottage, the dock and the kitchen table, made in Kenora. The first small batch arrives in 2027, and people on the list see it first.</p>
</div>
<div style="flex:0 1 380px;display:flex;flex-direction:column;gap:16px">
<p class="fine" style="font-size:17px">Small batches sell out fast. Pick what you'd like below and we'll let you know the moment it's ready.</p>
<a href="#shop-form" class="pill" style="align-self:flex-start;font-size:17px;padding:16px 28px">Get notified</a>
</div>
</div>
</section>
'''+GLAZE+'''
<section class="wrap shop-list" aria-labelledby="pieces-title">
<div class="section-head">
<h2 class="big" id="pieces-title">The first <span class="sq">pieces</span></h2>
<p class="sub">Designs in progress. Glazes and sizes may change as Cheryl tests them.</p>
</div>
<div class="products">
'''+pcards+'''</div>
</section>
<section class="wrap notes" aria-label="About the pieces">
<div><h3>Made in Kenora</h3><p>Every piece is thrown, trimmed and glazed by hand in the studio.</p></div>
<div><h3>Small batches</h3><p>No two are exactly alike, and each batch is limited by what fits in the kiln.</p></div>
<div><h3>Local pickup</h3><p>Pickup in Kenora is planned, with shipping options to follow.</p></div>
</section>
<section style="background:#0B4F5C;color:#F4F3EF" id="notify">
<div class="wrap" style="padding-top:96px;padding-bottom:96px;display:flex;flex-wrap:wrap;gap:40px 72px;align-items:flex-start;justify-content:space-between">
<div style="flex:1 1 380px;display:flex;flex-direction:column;gap:18px;max-width:560px">
<h2 style="margin:0;font-size:clamp(44px,6vw,88px);font-weight:800;font-stretch:75%;line-height:.92;letter-spacing:-.035em;color:#F2B33D">Get first pick of the <span class="sq">first batch</span></h2>
<p class="lead">Tell us what you'd like and you'll hear before the pieces go on sale at markets or online. Custom orders welcome.</p>
</div>
<div style="flex:1 1 440px;max-width:600px">
'''+signup("shop-interest","shop-form","Email address","Notify me","Thanks! You'll be first to hear when the pieces are ready.",shop_extra,"shop")+'''
</div>
</div>
</section>
'''+FOOT_JOIN('','',False)
open(OUT+'/shop.html','w').write(shop)
