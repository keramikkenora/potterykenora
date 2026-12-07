/* ---- after joining: tap what you're into ---- */
(function(){
var OPTS=[
['Classes','Wheel &amp; hand-building classes','<circle cx="24" cy="24" r="23" fill="#0B4F5C"/><ellipse cx="24" cy="34" rx="15" ry="4" fill="#CFE0E0"/><path d="M17 34 C15.5 27 17.5 22 21 19.5 C22 18.8 22.4 17 21.8 15.5 H26.2 C25.6 17 26 18.8 27 19.5 C30.5 22 32.5 27 31 34 Z" fill="#A9472B"/><path d="M8 33 Q6 36 9 38 M40 38 Q42 36 40 33" stroke="#F2B33D" stroke-width="2.2" fill="none" stroke-linecap="round"/>'],
['Summer workshops','Two hours, one mug, rainy-day plans','<circle cx="24" cy="24" r="23" fill="#F2B33D"/><circle cx="24" cy="24" r="8" fill="#A9472B"/><g stroke="#A9472B" stroke-width="3" stroke-linecap="round"><path d="M24 7v5M24 36v5M7 24h5M36 24h5M12 12l3.5 3.5M32.5 32.5L36 36M36 12l-3.5 3.5M15.5 32.5L12 36"/></g>'],
["Kids' camps","Half-day weeks of muddy hands",'<circle cx="24" cy="24" r="23" fill="#A9472B"/><path d="M17 36 V24 a2.5 2.5 0 0 1 5 0 V18 a2.5 2.5 0 0 1 5 0 V20 a2.5 2.5 0 0 1 5 0 V26 a2.5 2.5 0 0 1 4.5 1.5 L34 34 Q32 39 26 39 H22 Q17 39 17 36 Z" fill="#F4F3EF"/><path d="M12 30 a2.5 2.5 0 0 1 5 -2" stroke="#F4F3EF" stroke-width="5" stroke-linecap="round" fill="none"/>'],
['Buying pieces','Mugs, bowls and plates, first batch 2027','<circle cx="24" cy="24" r="23" fill="#A8C5B4"/><path d="M14 16 H30 V33 Q30 37 26 37 H18 Q14 37 14 33 Z" fill="#A9472B"/><path d="M14 16 H30 V22 Q27 24.5 25 22.5 Q22.5 25.5 20 22.5 Q17 24.5 14 22.5 Z" fill="#0B4F5C"/><path d="M30 21 Q37 21 37 26.5 Q37 31.5 30 31.5" stroke="#A9472B" stroke-width="3" fill="none"/>']
];
window.kPicker=function(form,email){
var box=document.createElement('div');box.className='picker';box.setAttribute('role','group');box.setAttribute('aria-labelledby',form.id+'-pk');
box.innerHTML='<p class="pk-ok"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#F2B33D"/><path d="M7 12.5l3.2 3.2L17 9" stroke="#2A1C15" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>You\'re on the list!</p>'+
'<p class="pk-q" id="'+form.id+'-pk">One quick tap: what are you most excited about?</p>'+
'<div class="pk-grid">'+OPTS.map(function(o){return '<button type="button" class="pk" aria-pressed="false" data-v="'+o[0]+'"><svg viewBox="0 0 48 48" aria-hidden="true">'+o[2]+'</svg><span><b>'+o[0]+'</b><small>'+o[1]+'</small></span><i aria-hidden="true"></i></button>';}).join('')+'</div>'+
'<div class="pk-actions"><button type="button" class="pk-done">Save my picks</button><button type="button" class="pk-skip">Skip</button></div>';
form.replaceWith(box);
box.querySelectorAll('.pk').forEach(function(b){b.addEventListener('click',function(){b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')==='true'?'false':'true');});});
function finish(text){box.innerHTML='<p class="pk-ok"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#F2B33D"/><path d="M7 12.5l3.2 3.2L17 9" stroke="#2A1C15" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'+text+'</p><p class="pk-q">A welcome note is on its way to your inbox.</p>';}
box.querySelector('.pk-skip').addEventListener('click',function(){finish("You're on the list!");});
box.querySelector('.pk-done').addEventListener('click',function(){
var picks=[].slice.call(box.querySelectorAll('.pk[aria-pressed=true]')).map(function(b){return b.getAttribute('data-v');});
if(!picks.length){finish("You're on the list!");return;}
var body='form-name=interests&email='+encodeURIComponent(email||'')+'&source='+encodeURIComponent(form.id)+'&interests='+encodeURIComponent(picks.join(', '));
fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:body}).catch(function(){});
finish('Got it, thanks! We\'ll send you the news that matters to you.');
});
var first=box.querySelector('.pk');if(first)first.focus({preventScroll:true});
};
})();
(function(){
var NS='http://www.w3.org/2000/svg';
function el(tag,attrs,parent){var e=document.createElementNS(NS,tag);for(var k in attrs)e.setAttribute(k,attrs[k]);if(parent)parent.appendChild(e);return e;}
function f(n){return Math.round(n*10)/10;}
/* All motion below is CSS transform/opacity keyframes (GPU-friendly). No SVG filters, no SMIL. */
function sty(e,o){var s='';for(var k in o)s+=k+':'+o[k]+';';e.setAttribute('style',s);return e;}
function pauseOffscreen(node){
  if(!('IntersectionObserver' in window))return;
  new IntersectionObserver(function(es){es.forEach(function(en){node.classList.toggle('off',!en.isIntersecting);});},{rootMargin:'80px'}).observe(node);
}

var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function div(cls,parent,style){var d=document.createElement('div');d.className=cls;if(style)d.setAttribute('style',style);parent.appendChild(d);return d;}

/* ---- wheel: SVG stays static; moving marks are GPU layers on top ---- */
var rings=document.getElementById('rings');
if(rings){
for(var y=150;y<=285;y+=15)el('path',{d:'M180 '+y+' Q260 '+(y+5)+' 340 '+y},rings);
var wsvg=rings.ownerSVGElement;
[].slice.call(wsvg.querySelectorAll('rect[fill^="url(#pot-"]')).forEach(function(n){n.remove();});
var art=document.createElement('div');art.className='wheel-art';wsvg.parentNode.insertBefore(art,wsvg);art.appendChild(wsvg);
var pot=div('pot-fx',art,'clip-path:polygon(9.5% 97.9%,6.7% 88.7%,5.4% 79.5%,5.5% 70.4%,7.1% 61.6%,10.1% 53.1%,14.4% 45.2%,20.1% 38.0%,27.0% 31.6%,31.1% 26.7%,33.1% 20.5%,33.1% 13.5%,31.1% 6.3%,68.9% 6.3%,66.9% 13.5%,66.9% 20.5%,68.9% 26.7%,73.0% 31.6%,79.9% 38.0%,85.6% 45.2%,89.9% 53.1%,92.9% 61.6%,94.5% 70.4%,94.6% 79.5%,93.3% 88.7%,90.5% 97.9%)');
if(!still){
[0,-.4,-.8,-1.2].forEach(function(b){div('mv line',pot,'animation-delay:'+b+'s');});
[[150,2.2,-.2],[188,2.6,-.9],[226,2.4,-.5],[262,2.8,-1.3],[282,2.2,-.7]].forEach(function(c){div('mv dot',pot,'--y:'+((c[0]-110)/190*100).toFixed(1)+'%;--d:'+(c[1]*2/148*100).toFixed(2)+'%;animation-delay:'+c[2]+'s');});
var hd=div('head-fx',art);
[0,-.53,-1.07].forEach(function(b){div('mv hm',hd,'animation-delay:'+b+'s');});
}
div('pot-shade',pot);
pauseOffscreen(art);
}

/* ---- glaze drips: static SVG rim + GPU-animated HTML drips ---- */
document.querySelectorAll('.glaze').forEach(function(band){
var svg=band.querySelector('svg'),g=svg&&svg.querySelector('.glaze-g');if(!g)return;
var seed=20280;function rnd(){seed=(seed*16807)%2147483647;return (seed-1)/2147483646;}
function r(a,b){return a+(b-a)*rnd();}
var stage=document.createElement('div');stage.className='glaze-stage';band.appendChild(stage);stage.appendChild(svg);
svg.setAttribute('width','2880');svg.setAttribute('height','300');
var pts=[],x=-60;while(x<=2960){pts.push([x,r(44,62)]);x+=r(30,64);}
var d='M-60 -80 H2960 V'+f(pts[pts.length-1][1]);
for(var i=pts.length-1;i>0;i--){var p=pts[i],q=pts[i-1],mx=(p[0]+q[0])/2;d+=' Q'+f(p[0])+' '+f(p[1])+' '+f(mx)+' '+f((p[1]+q[1])/2);}
d+=' L-60 '+f(pts[0][1])+' Z';
el('path',{d:d},g);
var rim='M'+f(pts[0][0])+' '+f(pts[0][1]-7);
for(var j=1;j<pts.length;j++){var a=pts[j-1],b=pts[j];rim+=' Q'+f(a[0])+' '+f(a[1]-7)+' '+f((a[0]+b[0])/2)+' '+f((a[1]+b[1])/2-7);}
el('path',{d:rim,fill:'none',stroke:'#DDF3F5','stroke-opacity':'.1','stroke-width':4,'stroke-linecap':'round'},svg);
var css='',n=0;x=r(0,30);
function kf(name,stops){css+='@keyframes '+name+'{'+stops.join('')+'}';}
while(x<2850){
  var w=r(26,54),L0=r(70,120),rad=w*.31,drops=rnd()<.66,h=L0-40,id='g'+(n++);
  var st=div('st',stage,'left:'+f(x)+'px;width:'+f(w)+'px;height:'+f(h+2)+'px');
  st.innerHTML='<svg viewBox="0 0 100 100" preserveAspectRatio="none"><path d="M-6 0 C8 26 20 58 22 100 L78 100 C80 58 92 26 106 0 Z"/></svg>';
  var tp=div('tp',stage,'left:'+f(x+w/2-rad)+'px;top:'+f(L0-rad)+'px;width:'+f(rad*2)+'px;height:'+f(rad*2)+'px');
  var dur,del;
  if(drops){
    var k=r(40,110),s1=(h+k)/h,s2=(h+k*.584)/h,s3=(h+k*.71)/h;
    dur=f(r(5.5,11));del=-f(r(0,dur));
    var fw=div('fw',stage),fl=div('fl',fw,'left:'+f(x+w/2-rad*.8)+'px;top:'+f(L0-rad*.8)+'px;width:'+f(rad*1.6)+'px;height:'+f(rad*1.6)+'px');
    var E1='animation-timing-function:cubic-bezier(.4,0,.6,1)',LN='animation-timing-function:linear',E2='animation-timing-function:cubic-bezier(.2,.8,.4,1)';
    kf(id+'s',['0%{transform:scaleY(1);'+E1+'}','50%{transform:scaleY('+f(s1*100)/100+');'+LN+'}','68%{transform:scaleY('+f(s1*100)/100+');'+E2+'}','73%{transform:scaleY('+f(s2*100)/100+');'+E1+'}','79%{transform:scaleY('+f(s3*100)/100+');'+E1+'}','100%{transform:scaleY(1)}']);
    var T=function(y,sc){return 'transform:translate3d(0,'+f(y)+'px,0) scale('+sc+')';};
    kf(id+'t',['0%{'+T(0,1)+';'+E1+'}','50%{'+T(k,1.33)+';'+LN+'}','68%{'+T(k,.83)+';'+E2+'}','73%{'+T(k*.584,1.07)+';'+E1+'}','79%{'+T(k*.71,1.04)+';'+E1+'}','100%{'+T(0,1)+'}']);
    kf(id+'f',['0%{'+T(0,1)+';'+E1+'}','50%{'+T(k,1.41)+';animation-timing-function:cubic-bezier(.6,0,.9,1)}','68%{'+T(k*1.37,1.64)+';animation-timing-function:cubic-bezier(.5,0,1,1)}','86%{'+T(330-L0,1.34)+'}','87%,100%{'+T(0,1)+'}']);
    if(!still){st.style.animation=id+'s '+dur+'s '+del+'s infinite';tp.style.animation=id+'t '+dur+'s '+del+'s infinite';fl.style.animation=id+'f '+dur+'s '+del+'s infinite';fw.style.animation='glzO '+dur+'s '+del+'s infinite linear';}
  }else{
    var kk=r(25,60);dur=f(r(8,14.8));del=-f(r(0,dur));
    kf(id+'s',['0%,100%{transform:scaleY(1)}','50%{transform:scaleY('+f((h+kk)/h*100)/100+')}']);
    kf(id+'t',['0%,100%{transform:translate3d(0,0,0) scale(1)}','50%{transform:translate3d(0,'+f(kk)+'px,0) scale(1.24)}']);
    if(!still){st.style.animation=id+'s '+dur+'s '+del+'s infinite cubic-bezier(.45,0,.55,1)';tp.style.animation=id+'t '+dur+'s '+del+'s infinite cubic-bezier(.45,0,.55,1)';}
  }
  x+=w+r(30,95);
}
var styleEl=document.createElement('style');styleEl.textContent=css;document.head.appendChild(styleEl);
function fit(){var bw=band.clientWidth,bh=band.clientHeight,sc=Math.max(bw/2880,bh/300);stage.style.transform='translateX(-50%) scale('+sc+')';}
fit();window.addEventListener('resize',fit,{passive:true});
pauseOffscreen(band);
});

/* ---- forms: submit to Netlify without leaving the page ---- */
document.querySelectorAll('form.signup').forEach(function(form){
  form.addEventListener('submit',function(ev){
    if(!window.fetch)return;
    ev.preventDefault();
    var btn=form.querySelector('button'),msg=form.querySelector('.msg');
    var fd=new FormData(form),parts=[],em=fd.get('email');
    fd.forEach(function(v,k){parts.push(encodeURIComponent(k)+'='+encodeURIComponent(v));});
    btn.disabled=true;msg.textContent='';
    if(em&&!fd.get('company')){try{fetch('https://app.kit.com/forms/10297652/subscriptions',{method:'POST',mode:'no-cors',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:'email_address='+encodeURIComponent(em)});}catch(e){}}
    fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:parts.join('&')})
      .then(function(r){if(!r.ok)throw 0;form.reset();if(form.hasAttribute('data-picker')&&window.kPicker){window.kPicker(form,em);}else{msg.textContent=form.getAttribute('data-success')||"You're on the list! A welcome note is on its way to your inbox.";}if(window.gtag)gtag('event','generate_lead',{form_id:form.id||form.getAttribute('name')||''});})
      .catch(function(){msg.textContent='Something went wrong. Please try again or email hello@potterykenora.com.';})
      .finally(function(){btn.disabled=false;});
  });
});
/* ---- shop: 'Notify me' on a product fills the form below ---- */
document.querySelectorAll('[data-product]').forEach(function(b){
b.addEventListener('click',function(){var box=document.querySelector('input[name=products][value="'+b.getAttribute('data-product')+'"]');if(box)box.checked=true;});
});
})();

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

/* Google Analytics 4 — loaded after the page is idle so it never slows rendering */
(function(){var ID='G-3YHRCLK357';window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments);};gtag('js',new Date());gtag('config',ID);
function load(){var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+ID;document.head.appendChild(s);}
function later(){('requestIdleCallback' in window)?requestIdleCallback(load,{timeout:3000}):setTimeout(load,1500);}
if(document.readyState==='complete')later();else window.addEventListener('load',later);})();
