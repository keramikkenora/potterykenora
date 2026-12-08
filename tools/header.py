LOGO='<svg class="mark" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="20" fill="#F2B33D"/><g transform="translate(20 20.5) scale(1.16) translate(-19.7 -21.3)"><path d="M26.5 16.5h2.2a5 5 0 0 1 0 10h-2.2" fill="none" stroke="#A9472B" stroke-width="3.2" stroke-linecap="round"/><path d="M10.5 12.5h17v13.5a5 5 0 0 1-5 5h-7a5 5 0 0 1-5-5z" fill="#A9472B"/><path d="M10.5 12.5h17v4.2c-1.1 0-1.3 1.3-1.3 2.5s-.7 1.9-1.4 1.9-1.4-.8-1.4-2.2-.6-2-1.6-2-1.4 1-1.4 3.2-.7 2.6-1.5 2.6-1.5-.9-1.5-2.9-.4-2.7-1.4-2.7-1.4.9-1.4 2.4-.7 1.6-1.4 1.6-1.3-.8-1.3-2.1-.4-2.2-1-2.2z" fill="#0B4F5C"/><rect x="10" y="11.2" width="18" height="2.6" rx="1.3" fill="#0B4F5C"/></g></svg><span>Keramik</span>'
def drips():
    import random
    random.seed(4)
    d='M0 0 H1200 V18 '
    x=1200
    parts=[]
    pts=[]
    xx=0
    while xx<1200:
        w=random.uniform(18,34);L=random.uniform(30,95)
        pts.append((xx+random.uniform(20,70),w,L)); xx=pts[-1][0]+w
    body=''.join(f'<path d="M{a:.0f} 16 C{a+w*.1:.0f} {16+L*.35:.0f} {a+w*.26:.0f} {16+L*.65:.0f} {a+w*.28:.0f} {16+L:.0f} A{w*.32:.1f} {w*.32:.1f} 0 0 0 {a+w*.72:.0f} {16+L:.0f} C{a+w*.74:.0f} {16+L*.65:.0f} {a+w*.9:.0f} {16+L*.35:.0f} {a+w:.0f} 16 Z"/>' for a,w,L in pts if a+w<1200)
    return f'<svg class="menu-drips" viewBox="0 0 1200 160" preserveAspectRatio="xMidYMin slice" aria-hidden="true"><rect width="1200" height="160" fill="#A9472B"/><g fill="#0B4F5C"><rect width="1200" height="20"/>{body}</g></svg>'
def header(cur='', cta_href='#join-footer', cta_label='Join the list'):
    items=[('/','Home','home'),('/#classes','Classes','classes'),('/blog/','Studio diary','blog'),('/shop','Shop','shop')]
    cur_attr=lambda k: ' aria-current="page"' if k==cur else ''
    desk=''.join(f'<a href="{h}"{cur_attr(k)}>{l}</a>' for h,l,k in items if k!='home')
    mob=''.join(f'<a href="{h}"{cur_attr(k)} style="--i:{i}"><small>0{i+1}</small><span>{l}</span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></a>' for i,(h,l,k) in enumerate(items))
    return f'''<header class="site-header" id="site-header">
<div class="wrap bar">
<a href="/" class="logo" aria-label="Keramik, home">{LOGO}</a>
<nav class="desk-nav" aria-label="Main">
{desk}
<a href="{cta_href}" class="pill">{cta_label}</a>
</nav>
<button class="burger" type="button" aria-expanded="false" aria-controls="site-menu"><span class="sr">Open menu</span><i></i><i></i><i></i></button>
</div>
</header>
<div class="menu" id="site-menu" aria-hidden="true">
<div class="wrap menu-inner">
<p class="menu-kicker">Pottery studio · Kenora, Ontario</p>
<nav class="menu-links" aria-label="Mobile">
{mob}
</nav>
<a href="{cta_href}" class="pill menu-cta">{cta_label}</a>
<div class="menu-meta">
<a href="mailto:hello@potterykenora.com">hello@potterykenora.com</a>
<a href="https://instagram.com/potterykenora" rel="noopener">Instagram</a>
</div>
</div>
{drips()}
</div>'''
CSS='''
/* ---------- site header + logo ---------- */
.site-header{position:sticky;top:0;z-index:60;background:#0B4F5C;color:#F4F3EF;transition:box-shadow .2s ease}
.site-header.scrolled{box-shadow:0 6px 24px rgba(6,47,56,.35)}
.site-header .bar{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:76px}
.logo{display:inline-flex;align-items:center;gap:10px;text-decoration:none;color:#F2B33D}
.logo .mark{width:40px;height:40px;flex:none;transition:transform .4s ease}
.logo:hover .mark{transform:rotate(-12deg)}
.logo span{font-size:30px;font-weight:800;font-stretch:75%;letter-spacing:-.025em;line-height:1}
.desk-nav{display:flex;align-items:center;gap:6px 26px}
.desk-nav a{color:#F4F3EF;text-decoration:none;font-size:16px;font-weight:500;padding:12px 0}
.desk-nav a:not(.pill):hover{text-decoration:underline;text-underline-offset:6px}
.desk-nav a[aria-current=page]{text-decoration:underline;text-decoration-color:#F2B33D;text-decoration-thickness:2px;text-underline-offset:6px}
.desk-nav a.pill{color:#2A1C15;padding:12px 22px;line-height:1.2;white-space:nowrap}
.burger{display:none;position:relative;width:48px;height:48px;border:0;border-radius:999px;background:#F2B33D;cursor:pointer;padding:0}
.burger i{position:absolute;left:14px;width:20px;height:2.5px;border-radius:2px;background:#2A1C15;transition:transform .3s ease,opacity .2s ease,top .3s ease}
.burger i:nth-of-type(1){top:16px}.burger i:nth-of-type(2){top:23px}.burger i:nth-of-type(3){top:30px}
.menu-open .burger i:nth-of-type(1){top:23px;transform:rotate(45deg)}
.menu-open .burger i:nth-of-type(2){opacity:0}
.menu-open .burger i:nth-of-type(3){top:23px;transform:rotate(-45deg)}
/* ---------- mobile menu ---------- */
.menu{position:fixed;inset:0;z-index:55;background:#0B4F5C;color:#F4F3EF;display:flex;flex-direction:column;justify-content:space-between;padding-top:76px;overflow-y:auto;visibility:hidden;opacity:0;transform:translateY(-12px);transition:opacity .3s ease,transform .3s ease,visibility 0s linear .3s}
.menu-open .menu{visibility:visible;opacity:1;transform:none;transition:opacity .3s ease,transform .3s ease}
.menu-inner{display:flex;flex-direction:column;gap:22px;padding-top:20px;padding-bottom:28px}
.menu-kicker{margin:0;font-size:14px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:#CFE0E0}
.menu-links{display:flex;flex-direction:column}
.menu-links a{display:flex;align-items:center;gap:14px;padding:12px 0;border-bottom:1px solid rgba(207,224,224,.22);color:#F2B33D;text-decoration:none;opacity:0;transform:translateY(14px);transition:opacity .4s ease,transform .4s ease;transition-delay:calc(.05s + var(--i)*.06s)}
.menu-open .menu-links a{opacity:1;transform:none}
.menu-links small{font-size:13px;font-weight:600;color:#CFE0E0;min-width:22px}
.menu-links span{flex:1;font-size:clamp(40px,11vw,64px);font-weight:800;font-stretch:75%;letter-spacing:-.03em;line-height:1}
.menu-links svg{width:26px;height:26px;color:#CFE0E0;transition:transform .2s ease}
.menu-links a:hover svg,.menu-links a[aria-current=page] svg{transform:translateX(4px);color:#F2B33D}
.menu-links a[aria-current=page] small{color:#F2B33D}
.menu-cta{align-self:stretch;text-align:center;font-size:18px!important;padding:18px 28px!important;color:#2A1C15!important}
.menu-meta{display:flex;flex-wrap:wrap;gap:6px 24px}
.menu-meta a{color:#F4F3EF;font-weight:600;font-size:16px;padding:8px 0;text-underline-offset:5px}
.menu-drips{display:block;width:100%;height:120px;flex:none}
body.menu-open{overflow:hidden}
@media (max-width:880px){.desk-nav{display:none}.burger{display:block}.site-header .bar{min-height:68px}.menu{padding-top:68px}.logo .mark{width:36px;height:36px}.logo span{font-size:28px}}
@media (min-width:881px){.menu{display:none}}
/* ---------- accents ---------- */
.hl{color:#F2B33D}
.sq{white-space:nowrap;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 120 12' preserveAspectRatio='none'%3E%3Cpath d='M2 8 Q15 2 30 7 T60 7 T90 6 T118 5' fill='none' stroke='%23A9472B' stroke-width='3.5' stroke-linecap='round'/%3E%3C/svg%3E") left 100%/100% .28em no-repeat;padding-bottom:.08em}
.sq.y{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 120 12' preserveAspectRatio='none'%3E%3Cpath d='M2 8 Q15 2 30 7 T60 7 T90 6 T118 5' fill='none' stroke='%23F2B33D' stroke-width='3.5' stroke-linecap='round'/%3E%3C/svg%3E")}
.hero-kicker{margin:0 0 18px;font-size:15px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#CFE0E0}
'''
JS='''
/* ---- header: shadow on scroll + mobile menu ---- */
(function(){
var hd=document.getElementById('site-header'),btn=document.querySelector('.burger'),menu=document.getElementById('site-menu');
if(!hd)return;
function onScroll(){hd.classList.toggle('scrolled',window.scrollY>8);}
window.addEventListener('scroll',onScroll,{passive:true});onScroll();
function setOpen(open){
document.body.classList.toggle('menu-open',open);
btn.setAttribute('aria-expanded',open?'true':'false');
btn.querySelector('.sr').textContent=open?'Close menu':'Open menu';
menu.setAttribute('aria-hidden',open?'false':'true');
if(open){var f=menu.querySelector('a');if(f)f.focus({preventScroll:true});}
}
btn.addEventListener('click',function(){setOpen(!document.body.classList.contains('menu-open'));});
menu.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){setOpen(false);});});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&document.body.classList.contains('menu-open')){setOpen(false);btn.focus();}});
window.addEventListener('resize',function(){if(window.innerWidth>880)setOpen(false);});
})();
'''
