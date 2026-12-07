# ---------- BLOG ----------
import os, datetime
from posts_content import POSTS
ILL={'WHEEL':WHEEL,'TILES':TILES,'RAIN':RAIN,'CLASS':CLASS,'KILN':KILN,'MAP':MAP}
published={p_['slug']:p_ for p_ in POSTS}
posts=[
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
        return f"""<article class="post live">
<a class="pic" href="/blog/{slug}" tabindex="-1" aria-hidden="true">{svgbox("0 0 400 250",ILL[il])}</a>
<div class="meta"><span class="tag-chip">{tag}</span><span class="tag-chip">· {pp['read']} min read</span></div>
<h3 style="font-size:24px;line-height:1.18;letter-spacing:-.01em"><a href="/blog/{slug}">{t}</a></h3>
<p>{d}</p>
<a class="readmore" href="/blog/{slug}" aria-label="Read: {t}">Read the post →</a>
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
<figure class="post-fig" aria-hidden="true">{svgbox("0 0 400 250",ILL[pp['il']])}</figure>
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
