(function(){
var d=document,reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
// header
var hdr=d.getElementById('hdr'),last=0;
function onScroll(){var y=window.scrollY;if(hdr){hdr.classList.toggle('solid',y>40);hdr.classList.toggle('hide',y>last&&y>400&&!d.body.classList.contains('menu-open'));}last=y;}
window.addEventListener('scroll',onScroll,{passive:true});onScroll();
// mobile nav
var bg=d.querySelector('.burger'),mn=d.getElementById('mnav');
if(bg&&mn){bg.addEventListener('click',function(){var o=bg.getAttribute('aria-expanded')==='true';bg.setAttribute('aria-expanded',!o);mn.hidden=o;d.body.classList.toggle('menu-open',!o);d.body.style.overflow=o?'':'hidden';});}
// videos
d.querySelectorAll('.vid').forEach(function(v){var b=v.querySelector('.vid-btn'),vid=v.querySelector('video');if(!b||!vid)return;b.addEventListener('click',function(){v.classList.add('playing');vid.controls=true;vid.play();});});
// industry tabs
d.querySelectorAll('[data-tabs]').forEach(function(t){var bs=t.querySelectorAll('[role=tab]');bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(x){x.setAttribute('aria-selected','false');d.getElementById(x.getAttribute('aria-controls')).hidden=true;});b.setAttribute('aria-selected','true');var p=d.getElementById(b.getAttribute('aria-controls'));p.hidden=false;if(window.gsap&&!reduce)gsap.from(p.children,{y:24,opacity:0,stagger:.07,duration:.6,ease:'power3.out'});});});});
// demo forms
d.querySelectorAll('form[data-demo]').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();var m=f.querySelector('.form-msg');if(m)m.classList.add('show');});});
if(!window.gsap||reduce){d.documentElement.classList.remove('js');return;}
gsap.registerPlugin(ScrollTrigger);
// split headings into words
d.querySelectorAll('[data-split]').forEach(function(el){
  var nodes=[].slice.call(el.childNodes),out=d.createDocumentFragment();
  nodes.forEach(function(n){
    if(n.nodeType===3){n.textContent.split(/(\s+)/).forEach(function(w){if(!w)return;if(/^\s+$/.test(w)){out.appendChild(d.createTextNode(' '));return;}var o=d.createElement('span');o.className='word';var i=d.createElement('span');i.textContent=w;o.appendChild(i);out.appendChild(o);});}
    else if(n.nodeName==='BR'){out.appendChild(n.cloneNode());}
    else{var o=d.createElement('span');o.className='word';var i=d.createElement('span');i.appendChild(n.cloneNode(true));o.appendChild(i);out.appendChild(o);}
  });
  el.innerHTML='';el.appendChild(out);
  var inner=el.querySelectorAll('.word>span');
  var hero=el.closest('.hero,.phero');
  gsap.from(inner,{yPercent:110,rotate:3,duration:1.15,ease:'expo.out',stagger:.055,delay:hero?.15:0,scrollTrigger:hero?null:{trigger:el,start:'top 85%'}});
});
// generic reveals
gsap.utils.toArray('.rv').forEach(function(el){el.style.transition='none';gsap.to(el,{onComplete:function(){el.style.transition='';},opacity:1,y:0,duration:1.1,ease:'power3.out',scrollTrigger:{trigger:el,start:'top 88%'}});});
// staggered groups
gsap.utils.toArray('[data-stagger]').forEach(function(g){var ch=[].slice.call(g.children);ch.forEach(function(c){c.style.transition='none';});gsap.from(ch,{y:60,opacity:0,duration:1,ease:'power3.out',stagger:.1,clearProps:'transform,opacity',onComplete:function(){ch.forEach(function(c){c.style.transition='';});},scrollTrigger:{trigger:g,start:'top 82%'}});});
// image clip reveals
gsap.utils.toArray('.rv-img').forEach(function(el){gsap.to(el,{clipPath:'inset(0% 0% 0% 0% round 22px)',duration:1.5,ease:'expo.out',scrollTrigger:{trigger:el,start:'top 85%'}});var im=el.querySelector('img');if(im)gsap.fromTo(im,{scale:1.18},{scale:1,duration:1.8,ease:'expo.out',scrollTrigger:{trigger:el,start:'top 85%'}});});
// parallax
gsap.utils.toArray('[data-speed]').forEach(function(el){var s=parseFloat(el.getAttribute('data-speed'));gsap.to(el,{yPercent:s*-30,ease:'none',scrollTrigger:{trigger:el.closest('section')||el,start:'top bottom',end:'bottom top',scrub:true}});});
// hero leaf
var hl=d.querySelector('.hero-leaf');
if(hl){gsap.from(hl,{opacity:0,scale:.82,rotate:-18,duration:2.2,ease:'expo.out',delay:.2});gsap.to(hl,{rotate:14,yPercent:22,ease:'none',scrollTrigger:{trigger:'.hero',start:'top top',end:'bottom top',scrub:true}});}
gsap.utils.toArray('.hero-sub,.hero-actions,.phero .lead,.phero .hero-actions,.crumbs,.phero .eyebrow,.hero .eyebrow').forEach(function(el,i){gsap.from(el,{y:30,opacity:0,duration:1.2,ease:'power3.out',delay:.55+i*.08});});
// counters
gsap.utils.toArray('[data-count]').forEach(function(el){var end=parseFloat(el.getAttribute('data-count')),pre=el.getAttribute('data-pre')||'',o={v:0};ScrollTrigger.create({trigger:el,start:'top 88%',once:true,onEnter:function(){gsap.to(o,{v:end,duration:2,ease:'power2.out',onUpdate:function(){el.textContent=pre+Math.round(o.v);}});}});});
// mission word highlight
gsap.utils.toArray('[data-scrub-words]').forEach(function(el){var t=el.textContent.trim().split(/\s+/);el.innerHTML=t.map(function(w){return '<span class="w">'+w+'</span>';}).join(' ');gsap.fromTo(el.querySelectorAll('.w'),{opacity:.28},{opacity:1,stagger:.08,ease:'none',scrollTrigger:{trigger:el,start:'top 80%',end:'bottom 45%',scrub:true}});});
// method steps line-in
gsap.utils.toArray('.steps .step').forEach(function(s,i){gsap.from(s,{x:-40,opacity:0,duration:1,ease:'power3.out',delay:i*.08,scrollTrigger:{trigger:s.parentNode,start:'top 80%'}});});
// horizontal drift for books
gsap.utils.toArray('[data-drift]').forEach(function(el){gsap.fromTo(el,{xPercent:6},{xPercent:-6,ease:'none',scrollTrigger:{trigger:el,start:'top bottom',end:'bottom top',scrub:true}});});
// CTA leaf spin
gsap.utils.toArray('.cta-leaf').forEach(function(el){gsap.fromTo(el,{rotate:-25,scale:.85},{rotate:25,scale:1.1,ease:'none',scrollTrigger:{trigger:el.parentNode,start:'top bottom',end:'bottom top',scrub:true}});});
// footer word
var fw=d.querySelector('.ftr-word');if(fw)gsap.from(fw,{yPercent:40,opacity:0,duration:1.6,ease:'expo.out',scrollTrigger:{trigger:fw,start:'top 95%'}});
window.addEventListener('load',function(){ScrollTrigger.refresh();});
})();
