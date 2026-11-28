import os,html
OUT='/workspace/fivepartleaf/site'
EMAIL='office@fivepartleaf.com'
LI='https://www.linkedin.com/company/fivepartleaf/'
AMZ_FPL='https://a.co/d/03Wx0YEh'; AMZ_BEHIND='https://a.co/d/05ds8j5q'
e=lambda s:html.escape(s,quote=True)
ARR='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'
CHEV='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
PLUS='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v16M4 12h16" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
PLAY='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.5v15l13-7.5z" fill="currentColor"/></svg>'
CONF='<span class="confirm">Confirm with client</span>'
SOON='<span class="tag">Coming soon · Not available to order yet</span>'
def mailto(subj): return f'mailto:{EMAIL}?subject={subj}'

SERV=[('leadership-assessments','Leadership Assessments','01'),('strategic-advisory','Strategic Advisory','02'),('facilitator-certification','Facilitator Certification','03'),('event-speaking','Event Speaking','04')]
RES=[('/resources/books-workbooks/','Books & Workbooks'),('/resources/printed-kits/','Printed Kits & Bundles'),('/pricing/','Offerings & Pricing'),('/perspectives/','Perspectives')]

def nav(active):
    on=lambda k:' class="on"' if active==k else ''
    sv=''.join(f'<a href="/services/{s}/"><span>{e(n)}</span><small>{i}</small></a>' for s,n,i in SERV)
    sv='<a href="/services/"><span>All Services</span><small>→</small></a>'+sv+'<a href="/resources/books-workbooks/"><span>Leadership Development &amp; Training</span><small>05</small></a>'
    rs=''.join(f'<a href="{h}"><span>{e(n)}</span></a>' for h,n in RES)
    msv=''.join(f'<a href="/services/{s}/">{e(n)}</a>' for s,n,i in SERV)+'<a href="/resources/books-workbooks/">Leadership Development &amp; Training</a>'
    mrs=''.join(f'<a href="{h}">{e(n)}</a>' for h,n in RES)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="hdr" id="hdr"><div class="wrap hdr-in">
<a class="brand" href="/" aria-label="Five Part Leaf home"><img src="/assets/img/leaf-gold-sm.png" alt="" width="38" height="34"><span>FIVE PART LEAF<small>LEADERSHIP &amp; STRATEGIC GROWTH ADVISORY</small></span></a>
<nav class="nav" aria-label="Main">
<a href="/about/"{on("about")}>About</a><a href="/approach/"{on("approach")}>Our Approach</a>
<div class="dd"><button type="button"{on("services")} aria-haspopup="true">Services {CHEV}</button><div class="dd-menu">{sv}</div></div>
<div class="dd"><button type="button"{on("resources")} aria-haspopup="true">Resources {CHEV}</button><div class="dd-menu">{rs}</div></div>
<a href="/perspectives/"{on("perspectives")}>Perspectives</a></nav>
<a class="btn btn-gold btn-sm hdr-cta" href="/contact/">Talk With Us {ARR}</a>
<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span></button></div></header>
<div class="mnav" id="mnav" hidden><div class="wrap"><nav aria-label="Mobile">
<a class="mnav-big" href="/">Home</a><a class="mnav-big" href="/about/">About</a><a class="mnav-big" href="/approach/">Our Approach</a>
<a class="mnav-big" href="/services/">Services</a><div class="mnav-sub">{msv}</div>
<a class="mnav-big" href="/resources/books-workbooks/">Resources</a><div class="mnav-sub">{mrs}</div>
<a class="mnav-big" href="/contact/">Contact</a>
<a class="btn btn-gold" href="/contact/">Start a conversation {ARR}</a></nav></div></div>'''

def footer():
    sv=''.join(f'<a href="/services/{s}/">{e(n)}</a>' for s,n,i in SERV)
    rs=''.join(f'<a href="{h}">{e(n)}</a>' for h,n in RES)
    return f'''<footer class="ftr"><div class="wrap">
<div class="ftr-top">
<div><a class="brand" href="/"><img src="/assets/img/leaf-gold-sm.png" alt="" width="38" height="34"><span>FIVE PART LEAF<small>LEADERSHIP &amp; STRATEGIC GROWTH ADVISORY</small></span></a>
<p class="tagline">Elevating People. Aligning Strengths. Accelerating Growth.</p>
<a href="mailto:{EMAIL}">{EMAIL}</a><a href="{LI}" rel="noopener" target="_blank">Follow Five Part Leaf on LinkedIn</a></div>
<div><h4>Company</h4><a href="/about/">About</a><a href="/approach/">Our Approach</a><a href="/perspectives/">Perspectives</a><a href="/contact/">Contact</a></div>
<div><h4>Services</h4><a href="/services/">All Services</a>{sv}</div>
<div><h4>Resources</h4>{rs}</div>
</div>
<div class="ftr-word" aria-hidden="true">Five Part Leaf</div>
<div class="ftr-bot"><span>© 2026 Five Part Leaf LLC {CONF}</span><span>People are the foundation. Growth is the outcome.</span></div>
</div></footer>'''

def cta(line1='People are the foundation.',line2='Growth is the outcome.'):
    return f'''<section class="cta dark"><img class="cta-leaf" src="/assets/img/leaf-gold.webp" alt="" aria-hidden="true">
<div class="wrap"><p class="eyebrow on-dark" style="display:flex;justify-content:center">Five Part Leaf</p>
<h2 class="big-quote" data-split>{e(line1)} <em>{e(line2.split()[0])}</em> {e(" ".join(line2.split()[1:]))}</h2>
<div class="hero-actions" style="justify-content:center"><a class="btn btn-gold" href="/contact/">Start a conversation {ARR}</a></div></div></section>'''

def page(path,title,desc,active,body,dark_hdr=True):
    canon=path
    doc=f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex, nofollow, noarchive">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website">
<meta name="theme-color" content="#00190b">
<link rel="icon" href="/assets/img/favicon.png"><link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,250..600;1,9..144,250..500&family=Inter+Tight:wght@400;500;600;700&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/site.css?v=4">
<script>document.documentElement.classList.add('js')</script>
</head><body>
{nav(active)}
<main id="main">
{body}
</main>
{footer()}
<script src="/assets/js/gsap.min.js" defer></script><script src="/assets/js/ScrollTrigger.min.js" defer></script><script src="/assets/js/main.js?v=4" defer></script>
</body></html>'''
    p=os.path.join(OUT,path.strip('/'),'index.html') if path!='/404' else os.path.join(OUT,'404.html')
    os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w').write(doc)

def phero(eyebrow,h1,lead='',crumbs=None,actions=''):
    cr=''
    if crumbs: cr='<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a>'+''.join(f'<span>/</span><a href="{h}">{n}</a>' if h else f'<span>/</span><span aria-current="page">{n}</span>' for h,n in crumbs)+'</nav>'
    return f'''<section class="phero dark"><div class="hero-bg"></div><div class="weave"></div><img class="phero-leaf" src="/assets/img/leaf-gold.webp" alt="" aria-hidden="true" data-speed="1.2">
<div class="wrap">{cr}<p class="eyebrow on-dark">{eyebrow}</p><h1 data-split>{h1}</h1>{f'<p class="lead">{lead}</p>' if lead else ''}{actions}</div></section>'''

def video(src,poster,label,title,portrait=False):
    return f'''<div class="vid{' portrait' if portrait else ''} rv"><video preload="none" playsinline poster="/assets/img/{poster}.webp" src="/assets/video/{src}.mp4" aria-label="{e(title)}"></video>
<button class="vid-btn" type="button" aria-label="Play video: {e(title)}"><span><span class="vl">{e(label)}</span><span class="vt">{e(title)}</span></span><span class="pl">{PLAY}</span></button></div>'''

DIMS=[('Vision &amp; Strategy','See possibilities and choose a clear direction.'),('Execution &amp; Operations','Turn priorities into reliable work.'),('People Leadership &amp; Development','Recognize strengths and support development.'),('Collaboration &amp; Alignment','Connect decisions, people, and shared priorities.'),('Business &amp; Growth','Explore opportunities and test sustainable growth.')]
STEPS=[('Discover','Assess strengths, capabilities, aspirations, and the organization’s needs.'),('Align','Map capability coverage, responsibility overlap, untapped talent, and team dynamics.'),('Develop','Support coaching, mentorship, training, internal advancement, and role redesign.'),('Complete','Identify genuine remaining gaps; recommend additional expertise or recruitment when needed.'),('Grow','Review outcomes over time and adjust the plan based on evidence.')]
def dims_html(): return '<div class="dims" data-stagger>'+''.join(f'<div class="dim"><span class="dim-leaf"></span><h3>{n}</h3><p>{d}</p></div>' for n,d in DIMS)+'</div>'
def steps_html(): return '<div class="steps">'+''.join(f'<div class="step"><span class="num">0{i+1}</span><h3>{n}</h3><p>{d}</p></div>' for i,(n,d) in enumerate(STEPS))+'</div>'

ESSAYS=[
 ('leadership-strengths-you-havent-discovered','STRENGTHS &amp; POTENTIAL','The Leadership Strengths You Haven’t Discovered Yet','How a supported opportunity can reveal capability a job title has hidden.',[
  'A capable employee can spend years being known for the work they do most often. The person who closes the books reliably may also be unusually good at explaining tradeoffs to a room full of operators. If the role offers few chances to do that, the organization will have little evidence of the second strength.',
  'Begin with a business problem that needs attention. Ask managers where someone already shows a relevant behavior on a small scale. Ask the employee what kind of work they would like to explore, then give them a bounded opportunity with clear support. In the finance example, that could mean co-leading one review of operating costs with a colleague who knows the audience.',
  'Agree in advance what you will look for. Did people understand the decision? Did the employee enjoy the work and want to build on it? Did the assignment create an unreasonable load? Review those answers together before expanding the responsibility. That gives the organization evidence and gives the person a say in what comes next.']),
 ('the-cost-of-misalignment','ORGANIZATIONAL ALIGNMENT','The Cost of Misalignment','Why shared priorities can still lead to conflicting decisions.',[
  'A leadership team can agree to improve the customer experience and still approve decisions that pull it in several directions. Sales may promise quicker delivery while operations reduces coverage to protect margins. Both teams may be performing well against their own measures. The resulting rework lands with the people who have the least authority to resolve it.',
  'Follow one decision from the meeting where it was made to the people responsible for carrying it out. Write down who could make the tradeoff, who held relevant information, and when the affected teams learned what had changed. The gaps often become clearer when you trace a specific decision.',
  'For the next decision of that kind, agree on the outcome, name the decision owner, and specify whose input is needed before a commitment is made. Then look for fewer reversals, handoffs, or escalations. A small test gives leaders something concrete to evaluate before changing the entire operating structure.']),
 ('the-missing-piece-in-your-leadership-team','COMPLEMENTARY LEADERSHIP','The Missing Piece in Your Leadership Team','How to identify what your next business goal requires from the team.',[
  'A team preparing to open a second location may have strong commercial judgment and a clear strategy. It can still struggle if nobody has time to help a new manager learn how to run the operation. The missing capability only becomes visible when the team spells out what the expansion requires.',
  'List the decisions and recurring responsibilities that will determine whether the new location works. Ask which leaders have demonstrated relevant strengths and where they will need support. The leader who spots the demand opportunity might work closely with the operator who can test staffing assumptions, while someone with coaching experience helps the new manager build confidence.',
  'Try those roles on a milestone with a review date. Watch whether information reaches the right people, whether decisions are clear, and whether the distribution of work is sustainable. If a gap remains after that trial, the team can decide whether to develop the capability internally or bring in help.'])]
def essays_html(exclude=None):
    return '<div class="essays'+(' two' if exclude else '')+'" data-stagger>'+''.join(f'<a class="essay" href="/perspectives/{s}/"><span class="idx">{c}</span><h3>{t}</h3><p>{d}</p><span class="link">Read the essay {ARR}</span></a>' for s,c,t,d,_ in ESSAYS if s!=exclude)+'</div>'

WB=[('Vision &amp; Strategy','Clarify a direction people can use.'),('Execution &amp; Operations','Make important work easier to carry through.'),('People Leadership &amp; Development','Give overlooked strengths room to develop.'),('Collaboration &amp; Alignment','Build shared understanding across the team.'),('Business &amp; Growth','Explore opportunity with disciplined tests.'),('Building the Whole Leadership Team','Bring the five dimensions into practice.')]
def books_html():
    return f'''<div class="books" data-stagger>
<div class="book"><img src="/assets/img/book-fpl.webp" alt="Five Part Leaf by Mayumi Auert front cover" width="865" height="1296" loading="lazy"><div><span class="idx">BOOK · MAYUMI AUERT</span><h3 style="margin-top:12px">Five Part Leaf</h3><p>Explore the five dimensions of leadership and learn to recognize the strengths your team already uses and the capabilities it could use more.</p><a class="btn btn-gold btn-sm" href="{AMZ_FPL}" target="_blank" rel="noopener">Buy now {ARR}</a></div></div>
<div class="book"><img src="/assets/img/book-behind.webp" alt="Behind the Five Part Leaf by Mayumi Auert front cover" width="1024" height="1536" loading="lazy"><div><span class="idx">BOOK · MAYUMI AUERT</span><h3 style="margin-top:12px">Behind the Five Part Leaf: Finding the Courage to Go After What You Want</h3><p>Mayumi’s personal story of finding the courage to pursue what matters and the experiences that shaped Five Part Leaf.</p><a class="btn btn-gold btn-sm" href="{AMZ_BEHIND}" target="_blank" rel="noopener">Buy now {ARR}</a></div></div>
</div>'''

# ---------------- HOME
home=f'''<section class="hero dark"><div class="hero-bg"></div><div class="weave"></div><div class="hero-glow"></div>
<div class="hero-leaf"><img src="/assets/img/leaf-gold.webp" alt="" width="249" height="220" fetchpriority="high"></div>
<div class="wrap"><p class="eyebrow on-dark">Leadership &amp; Strategic Growth Advisory</p>
<h1 data-split>Build a stronger <em>leadership</em> team.</h1>
<p class="hero-sub">Five Part Leaf helps founders and CEOs uncover overlooked strengths and see how their leaders can complement one another.</p>
<div class="hero-actions"><a class="btn btn-gold" href="/approach/">Explore Our Approach {ARR}</a><a class="btn btn-line" href="/contact/">Talk With Us</a></div></div>
<div class="hero-meta"><div class="wrap"><span>Elevating People · Aligning Strengths · Accelerating Growth</span><span class="scroll-cue">Scroll <i></i></span></div></div></section>
<div class="marquee" aria-hidden="true"><div class="marquee-track">{"".join(f"<span>{n}</span>" for n,_ in DIMS*4)}</div></div>

<section class="sec"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">What we do</p><h2 class="h2" data-split>Find the right support for your leaders.</h2></div><p class="rv">Find the right support for your leaders and what your business needs next.</p></div>
<div class="offer-grid" data-stagger>
<a class="offer" href="/services/leadership-assessments/"><div class="offer-top"><span class="idx">01 / EXPLORE</span></div><h3>Leadership Assessments</h3><p>Discover strengths your team may be overlooking.</p><span class="go">Explore this offering {ARR}</span></a>
<a class="offer" href="/services/strategic-advisory/"><div class="offer-top"><span class="idx">02 / EXPLORE</span></div><h3>Strategic Advisory</h3><p>Align your leadership team around what the business needs next.</p><span class="go">Explore this offering {ARR}</span></a>
<a class="offer" href="/resources/books-workbooks/"><div class="offer-top"><span class="idx">03 / EXPLORE</span><span class="tag">Coming soon</span></div><h3>Leadership Development Materials</h3><p>Turn insight into practice with the six-workbook series. Coming soon. Not available to order yet</p><span class="go">Explore this offering {ARR}</span></a>
</div></div></section>

<section class="sec dark" style="overflow:hidden"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow on-dark">The Five Part Leaf method</p><h2 class="h2" data-split>Five dimensions. One stronger whole.</h2></div><p class="rv">Our approach connects individual potential, team alignment, organizational design, development, and measurable business results.</p></div>
{dims_html()}
<p class="rv" style="margin-top:34px;font-size:15px;max-width:720px">Complementary leadership capabilities—not fixed labels for people.</p>
<div style="margin-top:110px">{steps_html()}</div>
<p class="rv" style="margin-top:40px"><a class="link" href="/approach/">Explore Our Approach {ARR}</a></p>
</div></section>

<section class="sec-sm dark" style="background:var(--forest)"><div class="wrap">
<div class="stats">
<div class="stat"><b data-count="5">5</b><span>Leadership dimensions</span></div>
<div class="stat"><b data-count="5">5</b><span>Steps: Discover, Align, Develop, Complete, Grow</span></div>
<div class="stat"><b data-count="6">6</b><span>Workbooks in the Leadership Development Series</span></div>
<div class="stat"><b data-count="2">2</b><span>Books by Mayumi Auert</span></div>
<div class="stat"><b data-count="90">90</b><span>Day team development plan</span></div>
</div></div></section>

<section class="sec cream"><div class="wrap split">
<div><p class="eyebrow">Put it into practice</p><h2 class="h2" data-split>Six workbooks. Practical work to take forward.</h2>
<p class="rv" style="margin-top:28px;font-size:19px;color:var(--muted)">Explore the six-workbook Leadership Development Series, from building individual strengths to putting together a 90-day team development plan.</p>
<p class="rv">{SOON}</p>
<p class="rv" style="margin-top:28px"><a class="btn btn-ink" href="/resources/books-workbooks/">Explore the workbook series {ARR}</a></p></div>
<div style="position:relative;height:560px" aria-hidden="true">
<img src="/assets/img/workbook-01.webp" alt="" loading="lazy" style="position:absolute;width:44%;left:2%;top:10%;transform:rotate(-8deg);box-shadow:20px 30px 50px rgba(0,25,11,.35);border-radius:4px" data-speed="0.6">
<img src="/assets/img/workbook-03.webp" alt="" loading="lazy" style="position:absolute;width:46%;left:28%;top:2%;z-index:2;box-shadow:20px 30px 50px rgba(0,25,11,.4);border-radius:4px" data-speed="1.1">
<img src="/assets/img/workbook-06.webp" alt="" loading="lazy" style="position:absolute;width:44%;right:0;top:22%;transform:rotate(7deg);box-shadow:20px 30px 50px rgba(0,25,11,.35);border-radius:4px" data-speed="0.8">
</div></div></section>

<section class="sec dark"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow on-dark">Books by Mayumi Auert</p><h2 class="h2" data-split>Read the method behind the work.</h2></div><p class="rv">Explore the five dimensions of leadership and learn to recognize the strengths your team already uses and the capabilities it could use more.</p></div>
{books_html()}
</div></section>

<section class="sec"><div class="wrap split">
<div class="frame rv"><div class="media tall rv-img"><img src="/assets/img/still-founder.webp" alt="Mayumi Auert, Founder, Five Part Leaf" width="720" height="1120" loading="lazy"></div></div>
<div><p class="eyebrow">Meet the founder</p><h2 class="h2" data-split>Mayumi Auert</h2>
<p class="rv" style="margin-top:26px;font-size:20px">Five Part Leaf brings thoughtful assessment, human conversation, and practical development together.</p>
<ul class="rv" style="list-style:none;padding:0;margin:30px 0;border-top:1px solid var(--line)">
<li style="padding:16px 0;border-bottom:1px solid var(--line);font:350 22px/1.3 var(--serif)">Recognize overlooked strengths.</li>
<li style="padding:16px 0;border-bottom:1px solid var(--line);font:350 22px/1.3 var(--serif)">Create opportunities to develop them.</li>
<li style="padding:16px 0;border-bottom:1px solid var(--line);font:350 22px/1.3 var(--serif)">Bring complementary people together.</li></ul>
<p class="rv"><a class="link" href="/about/">Meet Mayumi Auert {ARR}</a></p></div></div></section>

<section class="sec cream"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Perspectives</p><h2 class="h2" data-split>Essays for leaders building what’s next.</h2></div><p class="rv">Explore how overlooked strengths, unclear decisions, and gaps in team capability affect the way a business grows.</p></div>
{essays_html()}
<p class="rv" style="margin-top:40px"><a class="link" href="/perspectives/">Read Perspectives {ARR}</a></p>
</div></section>
{cta()}'''
page('/','Five Part Leaf | Leadership & Strategic Growth Advisory','Five Part Leaf helps founders and CEOs uncover overlooked strengths and see how their leaders can complement one another.','home',home)

# ---------------- ABOUT
VALUES=[('People First','Every person deserves to be heard, understood, and given opportunities to realize their potential.'),('Integrity &amp; Transparency','We act honestly, make evidence-based recommendations, and hold ourselves accountable.'),('Respect &amp; Dignity','We honor individuals, their experiences, their contributions, and their aspirations. We approach difficult conversations with compassion and professionalism.'),('Strength Through Alignment','We bring complementary capabilities together, develop talent, and create teams that work effectively toward shared goals.'),('Purposeful, Sustainable Growth','We turn insight into action, measure meaningful progress, and pursue lasting results for people and organizations.')]
about=phero('About Five Part Leaf','Build the business by developing its people.','What is right for people and what is right for the business should strengthen each other.',[('/about/','About')])+f'''
<section class="sec cream mission-sec"><div class="wrap mission-grid"><div class="mission-side"><p class="eyebrow">Our mission</p><img class="mission-leaf" src="/assets/img/leaf-gold.webp" alt="" aria-hidden="true" loading="lazy"></div>
<p class="mission" data-scrub-words>To unlock the potential within people and organizations through meaningful human connection, thoughtful assessment, and strategic alignment—developing talent, strengthening teams, and creating sustainable growth.</p></div></section>
<section class="sec"><div class="wrap split">
<div><p class="eyebrow">Meet the founder</p><h2 class="h2" data-split>Mayumi Auert</h2><p class="idx" style="margin:18px 0 26px">FOUNDER, FIVE PART LEAF</p>
<p class="rv" style="font-size:20px">Five Part Leaf brings thoughtful assessment, human conversation, and practical development together.</p>
<ul class="rv" style="list-style:none;padding:0;margin:30px 0;border-top:1px solid var(--line)">
<li style="padding:16px 0;border-bottom:1px solid var(--line);font:350 22px/1.3 var(--serif)">Recognize overlooked strengths.</li>
<li style="padding:16px 0;border-bottom:1px solid var(--line);font:350 22px/1.3 var(--serif)">Create opportunities to develop them.</li>
<li style="padding:16px 0;border-bottom:1px solid var(--line);font:350 22px/1.3 var(--serif)">Bring complementary people together.</li></ul>
<p class="rv" style="font-size:14.5px;color:var(--muted)">Founder bio and professional background {CONF}</p></div>
<div style="display:flex;justify-content:center">{video('Five_Part_Leaf_Founder_HD','still-founder','Founder introduction','Meet Mayumi Auert',True)}</div></div></section>
<section class="sec cream"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">The values behind the work</p><h2 class="h2" data-split>People first. Clear judgment. Meaningful progress.</h2></div></div>
<div class="values" data-stagger>{"".join(f'<div class="value"><h3>{n}</h3><p>{d}</p></div>' for n,d in VALUES)}</div>
<p class="rv" style="margin-top:44px"><a class="btn btn-line-dk" href="{LI}" target="_blank" rel="noopener">Follow Five Part Leaf on LinkedIn {ARR}</a></p>
</div></section>{cta()}'''
page('/about/','About Five Part Leaf | Mayumi Auert, Founder','Build the business by developing its people. Meet Mayumi Auert, founder of Five Part Leaf.','about',about)

# ---------------- APPROACH
appr=phero('Our Approach','The Five Part Leaf method','Our approach connects individual potential, team alignment, organizational design, development, and measurable business results.',[('/approach/','Our Approach')])+f'''
<section class="sec cream"><div class="wrap split">
<div><p class="eyebrow">The five parts of Five Part Leaf</p><h2 class="h2" data-split>Discover. Align. Develop. Complete. Grow.</h2><p class="rv" style="margin-top:26px;font-size:19px;color:var(--muted)">The dimensions describe capabilities. Discover, Align, Develop, Complete, and Grow describe how we put those capabilities to work.</p></div>
{video('Five_Part_Leaf_Approach_HD','still-approach','Watch','The five parts of Five Part Leaf')}
</div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><div><p class="eyebrow">How we work</p><h2 class="h2" data-split>Five steps, grounded in evidence.</h2></div></div>{steps_html()}</div></section>
<section class="sec dark"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow on-dark">Five dimensions</p><h2 class="h2" data-split>Five dimensions. One stronger whole.</h2></div><p class="rv">Complementary leadership capabilities—not fixed labels for people.</p></div>
{dims_html()}
<p class="rv" style="margin-top:40px;max-width:760px">The dimensions describe capabilities. Discover, Align, Develop, Complete, and Grow describe how we put those capabilities to work.</p>
</div></section>{cta()}'''
page('/approach/','Our Approach | The Five Part Leaf Method','Discover, Align, Develop, Complete, Grow: the Five Part Leaf method connects individual potential, team alignment and measurable business results.','approach',appr)

# ---------------- SERVICES HUB
hub=phero('Leadership &amp; Strategic Growth','Services','Find the right support for your leaders and what your business needs next.',[('/services/','Services')],f'<div class="hero-actions"><a class="btn btn-gold" href="/pricing/">Offerings &amp; Pricing {ARR}</a><a class="btn btn-line" href="/contact/">Talk With Us</a></div>')+f'''
<section class="sec cream"><div class="wrap split">
<div><p class="eyebrow">How assessments and advisory work</p><h2 class="h2" data-split>Start with your people. Build toward the goal.</h2></div>
{video('Five_Part_Leaf_Services_Original','still-services','Watch','How assessments and advisory work')}
</div></section>
<section class="sec"><div class="wrap"><div class="cards" data-stagger>
<div class="card"><span class="idx">01 / EXPLORE</span><h3>Strategic Advisory</h3><p>Get support aligning leaders around a business priority, clarifying who owns decisions, and following through on the work.</p><a class="link" href="/services/strategic-advisory/">Explore Strategic Advisory {ARR}</a></div>
<div class="card"><span class="idx">02 / EXPLORE</span><h3>Leadership Assessments</h3><p>Explore individual strengths and how team members’ capabilities complement one another.</p><a class="link" href="/services/leadership-assessments/">Explore Leadership Assessments {ARR}</a></div>
<div class="card"><span class="idx">03 / EXPLORE</span><h3>Leadership Development &amp; Training</h3><p>Explore the workbook series and ask about facilitated training for your team.</p><p>{SOON}</p><a class="link" href="/resources/books-workbooks/">Explore Leadership Development &amp; Training {ARR}</a></div>
<div class="card"><span class="idx">04 / EXPLORE</span><h3>Facilitator Certification</h3><p>See the planned Train-the-Trainer pathway, including the exam and live facilitation evaluation.</p><a class="link" href="/services/facilitator-certification/">Explore Facilitator Certification {ARR}</a></div>
<div class="card card-feature"><div><span class="idx">EVENTS &amp; CONVERSATIONS</span><h3 style="color:var(--white)">Event Speaking</h3><p>Invite Mayumi to speak at your leadership event or team gathering.</p></div><div><a class="btn btn-gold" href="/services/event-speaking/">Discuss your event {ARR}</a></div></div>
</div></div></section>{cta()}'''
page('/services/','Services | Five Part Leaf','Leadership assessments, strategic advisory, leadership development and training, facilitator certification and event speaking.','services',hub)

# ---------------- ASSESSMENTS
SECT=[('hc','Healthcare &amp; wellness','Clinical and operational leaders','How would you clarify decision ownership when clinical quality, client experience, and growth priorities compete?'),('ps','Professional services','Firm leaders and practice leads','How would you balance client delivery and business development while building capacity across the team?'),('ml','Multi-location businesses','Regional and location leaders','How would you give local leaders room to make decisions while keeping standards consistent across locations?'),('rt','Retail','Store, district, and retail operations leaders','Two stores are falling short of sales goals while staffing is tight. How would you decide what to standardize across both stores, what to coach, and what to leave to each store manager?'),('ot','Other industries','Founders and executive teams','How would you identify the capabilities your next stage requires and decide what to develop internally?')]
tabs=''.join(f'<button role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="{"true" if i==0 else "false"}">{n}<span>→</span></button>' for i,(k,n,w,q) in enumerate(SECT))
panels=''.join(f'<div class="ind-panel" role="tabpanel" id="p-{k}" aria-labelledby="t-{k}"{"" if i==0 else " hidden"}><span class="idx">ILLUSTRATIVE SCENARIO</span><h3>{n}</h3><p class="who">{w}</p><p class="q">{q}</p></div>' for i,(k,n,w,q) in enumerate(SECT))
STY=[('Visionary','Sets a direction and helps people see what could be possible.'),('Directive','Makes timely decisions and sets clear expectations when the team needs them.'),('Coaching','Develops people through feedback, questions, and opportunities to stretch.'),('Participative','Seeks input and brings different perspectives into decisions.'),('Delegative','Gives people ownership and room to decide how to deliver.')]
TEX=[('Vision','Decide what the second location should achieve and what the business will protect as it expands.'),('Execution','Turn those choices into staffing, readiness, and operating milestones.'),('People development','Prepare a new manager and coach the people taking on expanded responsibilities.'),('Collaboration','Agree who decides and how the two locations will share information.'),('Business growth','Test demand and capacity against the investment and track the results.')]
def acc(i,title,sub,tag,body,open_=False):
    return f'<details{" open" if open_ else ""}><summary><span class="idx">0{i}</span><div><h3>{title}</h3></div><span class="tag">{tag}</span><span class="pm">{PLUS}</span><span class="sub">{sub}</span></summary><div class="body">{body}</div></details>'
menu=''.join([
 acc(1,'Leadership Snapshot','A short reflection for individual leaders.','Complimentary · In development','<p>Complimentary Leadership Snapshot · In development. A short reflection for individual leaders and business owners on how you lead, the strengths you may be underusing, and what you want to develop next.</p>',True),
 acc(2,'Business Growth Pulse','Ten questions about how your business operates.','Complimentary · Preview',f'<p>The Business Growth Pulse is available by inquiry during launch.</p><p><a class="link" href="{mailto("Business%20Growth%20Pulse%20inquiry")}">Ask about the Business Growth Pulse {ARR}</a></p>'),
 acc(3,'Five Part Leaf leadership assessment','Explore demonstrated strengths and capabilities you could use more.','In development','<p>The working design includes approximately 35 scenario-, behavior-, and aspiration-based questions and is expected to take 15–20 minutes, subject to testing. The five dimensions are Vision &amp; Strategy, Execution &amp; Operations, People Leadership &amp; Development, Collaboration &amp; Alignment, and Business &amp; Growth.</p><h4 style="font:400 24px/1.2 var(--serif);margin:30px 0 8px">Leadership styles and working preferences</h4><p>Leaders can draw on several styles, depending on the team and the situation. These are examples of behaviors the assessment is being designed to explore.</p><div class="styles-list">'+''.join(f'<div><b>{n}</b>{d}</div>' for n,d in STY)+'</div><p>The leadership assessment also explores work preferences, such as how leaders make decisions, communicate, and respond to pressure.</p>'),
 acc(4,'Leadership Team Advantage','See how your leaders’ strengths fit together and where the team needs support.','In development','<p>Explore how complementary strengths might work together when a business opens a second location.</p><div class="team-ex">'+''.join(f'<div><b>{n}</b>{d}</div>' for n,d in TEX)+'</div><p>The full team assessment is in development. It will combine individual findings, interviews, and organizational context to examine role alignment, relationships, and capability gaps.</p>'),
 acc(5,'Organizational Growth Diagnostics','Find out where operating friction is slowing growth.','In development',f'<p>In development. A deeper advisory engagement will examine the evidence behind operating friction and turn findings into priorities for leadership, systems, and growth.</p><p><a class="link" href="/services/strategic-advisory/">Explore Strategic Advisory {ARR}</a></p>')])
MAP=[('Start with the goal.','Identify the decisions, responsibilities, and capabilities the team needs to deliver it.'),('Map complementary strengths.','Look at demonstrated abilities, work preferences, and strengths people could use more. For example, one leader may define where to grow, while another turns that direction into a plan and helps the team follow through.'),('Check how the team works together.','Use structured interviews where appropriate, relevant work evidence, and multiple perspectives to understand how leaders build trust, communicate, make decisions, and share accountability.'),('Act on gaps and overlaps.','Clarify who owns what, give people room to use underused strengths, and develop capabilities within the team. Consider outside expertise where gaps remain.')]
la=phero('Leadership Assessments','See the strengths your team has yet to use.','Explore individual strengths, how your leaders complement one another, and what your team needs to grow.',[('/services/','Services'),(None,'Leadership Assessments')],f'<div class="hero-actions"><a class="btn btn-gold" href="{mailto("Leadership%20assessment%20inquiry")}">Ask about leadership assessments {ARR}</a></div>')+f'''
<section class="sec dark" style="background:var(--forest);padding-top:110px"><div class="wrap">
<p class="eyebrow on-dark">Look beyond the obvious</p><h2 class="h2" data-split>Strengths take different forms.</h2>
<div class="strengths" style="margin-top:60px" data-stagger><div><small>01</small>Demonstrated</div><div><small>02</small>Latent</div><div><small>03</small>Unrecognized</div><div><small>04</small>Underutilized</div></div>
<p class="rv" style="margin-top:34px;font-size:19px;max-width:640px">Assessment findings begin a conversation. Human interviews and work evidence add context.</p>
</div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><div><p class="eyebrow">Assessment menu</p><h2 class="h2" data-split>Choose where to begin.</h2></div><p class="rv"><a class="link" href="/pricing/#assessments">See Offerings &amp; Pricing {ARR}</a></p></div>
<div class="acc rv">{menu}</div></div></section>
<section class="sec cream"><div class="wrap"><div class="sec-head"><div><p class="eyebrow">How we map team capabilities</p><h2 class="h2" data-split>From individual strengths to a team capability map.</h2></div><p class="rv">The leadership assessment explores what each leader brings. The team capability map shows how those strengths can work together toward a shared business goal.</p></div>
<div class="map-steps" data-stagger>{"".join(f'<div><span class="idx">0{i+1}</span><b>{n}</b>{d}</div>' for i,(n,d) in enumerate(MAP))}</div>
<p class="rv" style="margin-top:40px;font-size:19px;max-width:820px">The team capability map shows where strengths reinforce each other, where ownership overlaps, and which capabilities need more coverage. It informs an actionable development plan.</p></div></section>
<section class="sec dark"><div class="wrap"><div class="sec-head"><div><p class="eyebrow on-dark">Industry</p><h2 class="h2" data-split>Explore the leadership assessment by industry</h2></div><p class="rv">See how the working assessment could apply in your sector. These are illustrative scenarios. The leadership assessment is in development.</p></div>
<div class="ind rv" data-tabs><div class="ind-tabs" role="tablist" aria-label="Select an industry">{tabs}</div><div>{panels}</div></div>
<p class="rv" style="margin-top:40px"><a class="btn btn-gold" href="{mailto("Leadership%20assessment%20inquiry")}">Ask about leadership assessments {ARR}</a></p></div></section>
<section class="sec-sm cream"><div class="wrap"><div class="acc"><details><summary><span class="idx">§</span><div><h3>Consent and confidentiality</h3></div><span></span><span class="pm">{PLUS}</span></summary><div class="body"><p>Before participation, we explain how information will be used, who can see it, and the limits of confidentiality. Private individual responses and employer-facing aggregate insights serve different purposes. Sensitive personal aspirations and interview disclosures require explicit permission before sharing with an employer. Individual results inform professional judgment. Employment, promotion, and termination decisions require evidence beyond unvalidated assessment scores.</p></div></details></div></div></section>{cta()}'''
page('/services/leadership-assessments/','Leadership Assessments | Five Part Leaf','See the strengths your team has yet to use. Explore individual strengths, how your leaders complement one another, and what your team needs to grow.','services',la)

# ---------------- ADVISORY
ENG=[('Assessment-only','Individual assessments and a defined report or organizational overview.'),('Assessment + interviews','Structured conversations add context and provide a richer picture of the team.'),('Alignment engagement','Team capability mapping, responsibility analysis, and an actionable development plan.'),('Ongoing advisory','Multi-month check-ins, coaching, training, and targeted department support.'),('Long-term partnership','Repeat measurement, leadership support, capability planning, and organizational improvement.')]
sa=phero('Strategic Advisory · Human-led, technology-supported','Align leadership with what the business needs next.','We help executive teams identify where decisions stall, where ownership overlaps, and which capabilities the strategy needs next.',[('/services/','Services'),(None,'Strategic Advisory')],f'<div class="hero-actions"><a class="btn btn-gold" href="/contact/">Start a conversation {ARR}</a><a class="btn btn-line" href="/pricing/#advisory">Offerings &amp; Pricing</a></div>')+f'''
<section class="sec"><div class="wrap"><div class="sec-head"><div><p class="eyebrow">Engagements</p><h2 class="h2" data-split>Five ways to work together.</h2></div><p class="rv">Get support aligning leaders around a business priority, clarifying who owns decisions, and following through on the work.</p></div>
<div class="rows" data-stagger>{"".join(f'<div class="row"><span class="idx">0{i+1} / ENGAGEMENT</span><h3>{n}</h3><p>{d}</p></div>' for i,(n,d) in enumerate(ENG))}</div></div></section>
<section class="sec dark"><div class="wrap split">
<div><p class="eyebrow on-dark">Shared expectations</p><h2 class="h2" data-split>Scope and measurement</h2>
<p class="rv" style="margin-top:28px">We are developing options for modular services and longer engagements. Pricing and service terms are in development. Engagements begin with a baseline and a small set of client-specific outcomes, such as role clarity, collaboration, internal mobility, or operational performance. We review progress at 30, 60, and 90 days where appropriate.</p></div>
<div class="stats" style="grid-template-columns:repeat(3,1fr);border-top:0">
<div class="stat"><b data-count="30">30</b><span>Day review</span></div><div class="stat"><b data-count="60">60</b><span>Day review</span></div><div class="stat"><b data-count="90">90</b><span>Day review</span></div></div>
</div></section>{cta()}'''
page('/services/strategic-advisory/','Strategic Advisory | Five Part Leaf','Align leadership with what the business needs next. Human-led, technology-supported strategic advisory for executive teams.','services',sa)

# ---------------- FACILITATOR
CS=[('01 / LEARN','Understand the method','Study the paperback and manual. Explain the five dimensions, the five steps, and the difference between potential and readiness.'),('02 / PRACTICE','Build facilitation skill','Work through teach-backs, scenarios, knowledge checks, and a complete session rehearsal.'),('03 / PREPARE','Use the study resources','Use the Study Guide, practice questions, answer explanations, and rehearsal rubric to identify where another attempt would help.'),('04 / DEMONSTRATE','Complete both evaluations','The planned pathway includes an online Digital Certification Exam and a separate live facilitation evaluation. A credential follows fulfillment of all approved requirements.')]
fc=phero('Train the Trainer','Facilitator Certification','Prepare to use the Five Part Leaf method with leadership teams. The Train-the-Trainer pathway is in development.',[('/services/','Services'),(None,'Facilitator Certification')],f'<div class="hero-actions"><a class="btn btn-gold" href="{mailto("Facilitator%20certification%20inquiry")}">Ask about facilitator certification {ARR}</a></div>')+f'''
<section class="sec cream"><div class="wrap split">
<div><p class="eyebrow">Training and facilitator certification</p><h2 class="h2" data-split>Prepare to guide the work.</h2><p class="rv" style="margin-top:24px;font-size:19px;color:var(--muted)">The planned pathway combines independent study, practice, and evaluation.</p></div>
{video('Five_Part_Leaf_Facilitator_Original','still-facilitator','Watch','Training and facilitator certification')}
</div></section>
<section class="sec dark"><div class="wrap"><div class="sec-head"><div><p class="eyebrow on-dark">The planned pathway</p><h2 class="h2" data-split>Learn. Practice. Prepare. Demonstrate.</h2></div></div>
<div class="cert-steps" data-stagger>{"".join(f'<div><span class="idx">{a}</span><h3>{b}</h3><p>{c}</p></div>' for a,b,c in CS)}</div></div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><div><p class="eyebrow">What the preparation develops</p><h2 class="h2" data-split>Knowledge. Judgment. Application.</h2></div></div>
<div class="chips" data-stagger><span>Methodology knowledge</span><span>Facilitation</span><span>Ethical judgment</span><span>Practical application</span><span>Communication</span></div></div></section>
<section class="sec cream"><div class="wrap split" style="align-items:start">
<div><p class="eyebrow">Materials in the planned pathway</p><h2 class="h2" data-split>Manual. Study Guide. Binder.</h2></div>
<div><div class="rows" data-stagger>
<div class="row" style="grid-template-columns:1fr 1.3fr"><h3 style="font-size:28px">Certification Manual</h3><p>methodology, facilitation practice, work evidence, and evaluation preparation.</p></div>
<div class="row" style="grid-template-columns:1fr 1.3fr"><h3 style="font-size:28px">Study Guide</h3><p>focused preparation and rehearsal support.</p></div>
<div class="row" style="grid-template-columns:1fr 1.3fr"><h3 style="font-size:28px">Facilitator Binder</h3><p>tools for planning and guiding sessions.</p></div></div>
<p class="rv" style="margin-top:30px;color:var(--muted)">The pathway is in development. Eligibility, fees, passing scores, exam rules, and credential requirements await approval. Enrollment is not open.</p>
<p class="rv"><a class="btn btn-ink" href="{mailto("Facilitator%20certification%20inquiry")}">Ask about facilitator certification {ARR}</a></p></div></div></section>{cta()}'''
page('/services/facilitator-certification/','Facilitator Certification | Five Part Leaf','Prepare to use the Five Part Leaf method with leadership teams. The Train-the-Trainer pathway is in development.','services',fc)

# ---------------- SPEAKING
sp=phero('Events &amp; Conversations','Event Speaking','Invite Mayumi to speak at your leadership event or team gathering.',[('/services/','Services'),(None,'Event Speaking')],f'<div class="hero-actions"><a class="btn btn-gold" href="{mailto("Event%20speaking%20inquiry")}">Discuss your event {ARR}</a></div>')+f'''
<section class="sec"><div class="wrap split">
<div class="frame rv"><div class="media tall rv-img"><img src="/assets/img/still-founder.webp" alt="Mayumi Auert" width="720" height="1120" loading="lazy"></div></div>
<div><p class="eyebrow">Invite Mayumi to Speak</p><h2 class="h2" data-split>Bring the conversation to your audience.</h2>
<p class="rv" style="margin-top:24px;font-size:19px">Planning a leadership event or team gathering? Tell us about your audience, preferred date, and topic.</p>
<p class="rv" style="color:var(--muted)">Speaking engagements for leadership events and team gatherings.</p>
<h4 class="idx rv" style="margin:34px 0 10px">WHAT TO INCLUDE</h4>
<ul class="rv" style="list-style:none;padding:0;margin:0 0 34px;border-top:1px solid var(--line)">
<li style="padding:16px 0;border-bottom:1px solid var(--line);font:350 21px/1.3 var(--serif)">Your event and audience.</li>
<li style="padding:16px 0;border-bottom:1px solid var(--line);font:350 21px/1.3 var(--serif)">The date, location, or virtual format.</li>
<li style="padding:16px 0;border-bottom:1px solid var(--line);font:350 21px/1.3 var(--serif)">The conversation you want to bring to your audience.</li></ul>
<p class="rv" style="font-size:15px;color:var(--muted)">Pricing to be confirmed. {CONF}</p>
<p class="rv"><a class="btn btn-ink" href="{mailto("Event%20speaking%20inquiry")}">Discuss your event {ARR}</a></p></div></div></section>
<section class="sec cream"><div class="wrap"><div class="sec-head"><div><p class="eyebrow">Perspectives</p><h2 class="h2" data-split>Ideas Mayumi writes about.</h2></div><p class="rv">Essays on developing people, aligning leaders, and building stronger teams.</p></div>{essays_html()}<p class="rv" style="margin-top:30px;font-size:14px;color:var(--muted)">Speaking topics {CONF}</p></div></section>{cta()}'''
page('/services/event-speaking/','Event Speaking | Invite Mayumi Auert to Speak','Invite Mayumi Auert to speak at your leadership event or team gathering.','services',sp)

# ---------------- BOOKS & WORKBOOKS
wb=''.join(f'<div class="wb"><figure><img src="/assets/img/workbook-0{i+1}.webp" alt="{n.replace("&amp;","&")} workbook cover" width="765" height="990" loading="lazy"></figure><span class="idx">WORKBOOK 0{i+1}</span><h3>{n}</h3><p>{d}</p></div>' for i,(n,d) in enumerate(WB))
bw=phero('Resources for real development','Leadership Development Materials','Give leaders practical exercises they can apply to a shared business goal.',[('/resources/books-workbooks/','Books &amp; Workbooks')])+f'''
<section class="sec cream"><div class="wrap split">
<div><p class="eyebrow">Meet the books</p><h2 class="h2" data-split>Books by Mayumi Auert</h2></div>
{video('Five_Part_Leaf_Books_HD','still-books','Watch','Meet the books')}
</div></section>
<section class="sec dark"><div class="wrap">{books_html()}
<div class="card" style="margin-top:30px;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:20px"><div><p style="margin:0 0 10px;color:var(--white);font:350 24px/1.3 var(--serif)">A hardcover gift edition is in development.</p>{SOON}</div><a class="btn btn-line" href="{mailto("Hardback%20gift%20edition%20inquiry")}">Ask about the gift edition {ARR}</a></div>
</div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><div><p class="eyebrow">Leadership Development Series</p><h2 class="h2" data-split>Six workbooks. Practical work to take forward.</h2></div><div class="rv"><p>Five leadership dimensions, followed by one workbook that brings the team together.</p><p style="font-size:15px">Six completed participant workbooks. Ready for print proofing.</p>{SOON}</div></div>
<div class="wb-grid" data-stagger>{wb}</div></div></section>
<section class="sec cream" id="digital"><div class="wrap"><div class="pgroup" style="border:0;padding:0">
<div><p class="eyebrow">Digital Training Materials</p><h2>Digital pricing is tentative.</h2><div class="note">{SOON}</div></div>
<div class="plist"><div class="pitem"><h4>Participant Workbook</h4><span class="pr">$49</span></div><div class="pitem"><h4>Facilitator Guide</h4><span class="pr">$149</span></div><div class="pitem"><h4>Digital Team Training Kit<small>up to 10 participants</small></h4><span class="pr">$395</span></div>
<div class="pitem"><h4>Printed Kits &amp; Bundles<small>Coming soon. Not available to order yet</small></h4><a class="pr soft" href="/resources/printed-kits/">View printed kits and bundle details →</a></div></div>
</div></div></section>{cta()}'''
page('/resources/books-workbooks/','Books & Workbooks | Leadership Development Materials | Five Part Leaf','Books by Mayumi Auert and the six-workbook Leadership Development Series.','resources',bw)

# ---------------- PRINTED KITS
pk=phero('Printed Kits &amp; Bundles','Printed Kits &amp; Bundles','Explore the printed materials for participants and facilitators. Pricing depends on production, packaging, and shipping.',[('/resources/books-workbooks/','Resources'),(None,'Printed Kits')])+f'''
<section class="sec"><div class="wrap"><div class="kits" data-stagger>
<div class="kit"><div class="kit-img"><img src="/assets/img/workbook-01.webp" alt=""><img src="/assets/img/workbook-02.webp" alt=""><img src="/assets/img/workbook-03.webp" alt=""><img src="/assets/img/workbook-04.webp" alt=""></div><div class="kit-body"><span class="idx">TEAM LEARNING / UP TO 10 PARTICIPANTS</span><h3>Printed Team Training Kit</h3><p>Includes participant workbooks and pens for up to 10 people. Leadership notebooks are available as an optional add-on.</p><p>{SOON}</p><a class="link" href="/contact/">Ask about a team kit {ARR}</a></div></div>
<div class="kit"><div class="kit-img"><img src="/assets/img/workbook-06.webp" alt=""><img src="/assets/img/book-fpl.webp" alt=""></div><div class="kit-body"><span class="idx">FACILITATOR MATERIALS</span><h3>Train-the-Trainer Kit</h3><p>Facilitator manual, leadership notebook, pen, facilitator lanyard and badge holder, and a certification next-steps card.</p><p>{SOON}</p><a class="link" href="/services/facilitator-certification/">Explore facilitator preparation {ARR}</a></div></div>
<div class="kit"><div class="kit-img"><img src="/assets/img/workbook-05.webp" alt=""></div><div class="kit-body"><span class="idx">INDIVIDUAL</span><h3>Printed Individual Bundle</h3><p>Contents and pricing are being finalized.</p><p>{SOON}</p><a class="link" href="/resources/books-workbooks/">Leadership Development Materials {ARR}</a></div></div>
</div><p class="rv" style="margin-top:40px"><a class="link" href="/pricing/">Offerings &amp; Pricing {ARR}</a></p></div></section>{cta()}'''
page('/resources/printed-kits/','Printed Kits & Bundles | Five Part Leaf','Printed materials for participants and facilitators.','resources',pk)

# ---------------- PRICING
def pi(n,p,sub='',soft=False,href=None):
    s=f'<small>{sub}</small>' if sub else ''
    pr=f'<a class="pr soft" href="{href}">{p} →</a>' if href else f'<span class="pr{" soft" if soft else ""}">{p}</span>'
    return f'<div class="pitem"><h4>{n}{s}</h4>{pr}</div>'
G=[('assessments','Assessments &amp; Consultation','',[pi('Leadership Snapshot','Free'),pi('Business Growth Pulse','Free'),pi('Introductory Consultation','Free','20 minutes'),pi('One-on-One Strategy Session','$450','75 minutes · Includes written next steps.'),pi('Five Part Leaf leadership assessment + report','$295'),pi('Leadership assessment + private debrief','$595')]),
 ('advisory','Team &amp; Organizational Advisory','',[pi('Leadership Team Advantage','From $4,500'),pi('Organizational Growth Diagnostic','From $6,500'),pi('Ongoing Strategic Advisory','Custom proposal',soft=True)]),
 ('materials','Leadership Development Materials',SOON,[pi('Participant Workbook','$49'),pi('Facilitator Guide','$149'),pi('Digital Team Training Kit','$395','up to 10 participants')]),
 ('printed','Printed Kits &amp; Bundles',SOON,[pi('Printed Individual Bundle','Coming soon',soft=True),pi('Printed Team Training Kit','Coming soon','up to 10 participants',soft=True),pi('Train-the-Trainer Kit','Coming soon',soft=True)]),
 ('training','Training, Certification &amp; Membership',f'<a class="link" href="{mailto("Training%20or%20certification%20inquiry")}">Ask about training or certification {ARR}</a>',[pi('Standalone and live team training','Request a quote',href='/contact/'),pi('Train-the-Trainer facilitator training','Request a quote',href='/contact/'),pi('Facilitator Certification','Inquire about pricing','Planned digital exam and separate live facilitation evaluation. Enrollment by inquiry only.',href='/contact/'),pi('Member resource library','Coming soon','monthly or annual · Basic customer login for purchased materials is free.',soft=True)]),
 ('speaking','Event Speaking','<p>Speaking engagements for leadership events and team gatherings.</p>',[pi('Event Speaking','Discuss your event','Pricing to be confirmed.',href='/services/event-speaking/')])]
tabsP=''.join(f'<a href="#{k}">{n}</a>' for k,n,_,_ in [('assessments','Assessments',0,0),('advisory','Advisory',0,0),('materials','Materials',0,0),('printed','Printed Kits',0,0),('training','Training',0,0),('speaking','Speaking',0,0)])
pr=phero('Offerings &amp; Pricing','Offerings &amp; Pricing',f'Prices and product configurations are tentative. {CONF}',[('/pricing/','Offerings &amp; Pricing')])+f'''
<section style="padding:0 0 120px"><div class="wrap"><nav class="ptabs" aria-label="Pricing sections">{tabsP}</nav>
{"".join(f'<div class="pgroup" id="{k}"><div><h2 data-split>{n}</h2><div class="note">{note}</div></div><div class="plist rv">{"".join(items)}</div></div>' for k,n,note,items in G)}
</div></section>{cta()}'''
page('/pricing/','Offerings & Pricing | Five Part Leaf','Assessments, advisory, leadership development materials, printed kits, training and speaking.','resources',pr)

# ---------------- PERSPECTIVES
ph=phero('Perspectives','Perspectives','Essays on developing people, aligning leaders, and building stronger teams.',[('/perspectives/','Perspectives')])+f'''
<section class="sec cream"><div class="wrap">{essays_html()}</div></section>{cta()}'''
page('/perspectives/','Perspectives | Five Part Leaf','Essays on developing people, aligning leaders, and building stronger teams.','perspectives',ph)
for s,c,t,d,paras in ESSAYS:
    body=phero(c,t,d,[('/perspectives/','Perspectives'),(None,'Essay')])+f'''
<section class="sec"><div class="wrap"><article class="article"><p class="byline">Five Part Leaf | Leadership &amp; Strategic Growth Advisory</p>{"".join(f'<p class="rv">{p}</p>' for p in paras)}</article></div></section>
<section class="sec cream"><div class="wrap"><div class="sec-head"><div><p class="eyebrow">Keep reading</p><h2 class="h2" data-split>More Perspectives</h2></div></div>{essays_html(s)}</div></section>{cta()}'''
    page(f'/perspectives/{s}/',f'{html.unescape(t)} | Five Part Leaf Perspectives',html.unescape(d),'perspectives',body)

# ---------------- CONTACT
form_note=f'<p class="form-note">This form is a design preview and does not send yet. Please email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p><div class="form-msg" role="status">Thanks. This preview form doesn’t send messages yet. Please email {EMAIL}.</div>'
ct=phero('Contact','Let’s talk about what’s next.','Tell us what is changing in your organization and the leadership decisions you are facing.',[('/contact/','Contact')])+f'''
<section class="sec cream"><div class="wrap"><div class="paths" data-stagger>
<div class="path" id="introduction"><span class="idx">01 / LEADERSHIP &amp; ORGANIZATIONS</span><h2>Start a conversation</h2><p>A brief note about your organization, your priorities, and your timeline will help us prepare for an introductory conversation.</p>
<h4>What to include</h4><ul><li>Your organization and role.</li><li>The leadership decision or business goal on your mind.</li><li>Your preferred timeline.</li></ul>
<form class="form" data-demo><label>Name<input name="name" autocomplete="name"></label><label>Email<input name="email" type="email" autocomplete="email"></label><label class="full">Organization and role<input name="org"></label><label class="full">The leadership decision or business goal on your mind<textarea name="goal"></textarea></label><label class="full">Preferred timeline<input name="timeline"></label>
<div class="full" style="display:flex;flex-wrap:wrap;gap:12px"><button class="btn btn-ink" type="submit">Request an introduction {ARR}</button><a class="btn btn-line-dk" href="{mailto("Five%20Part%20Leaf%20introductory%20conversation")}">Email instead</a></div>{form_note}</form></div>
<div class="path dk" id="speaking"><span class="idx">02 / EVENTS &amp; SPEAKING</span><h2>Invite Mayumi to Speak</h2><p>Planning a leadership event or team gathering? Tell us about your audience, preferred date, and topic.</p>
<h4>What to include</h4><ul><li>Your event and audience.</li><li>The date, location, or virtual format.</li><li>The conversation you want to bring to your audience.</li></ul>
<a class="btn btn-gold" href="{mailto("Event%20speaking%20inquiry")}">Discuss your event {ARR}</a></div>
</div></div></section>
<section class="sec dark" style="text-align:center"><div class="wrap"><p class="eyebrow on-dark" style="display:flex;justify-content:center">Email</p><a class="mail-big" href="mailto:{EMAIL}">{EMAIL}</a>
<p style="margin-top:34px"><a class="link" href="{LI}" target="_blank" rel="noopener">Follow Five Part Leaf on LinkedIn {ARR}</a></p>
<p style="margin-top:20px;font-size:14px">Phone, location and response time {CONF}</p></div></section>'''
page('/contact/','Contact Five Part Leaf | Start a Conversation','Tell us what is changing in your organization and the leadership decisions you are facing.','contact',ct)

# ---------------- 404
nf=phero('404','This page has moved on.','The page you’re looking for isn’t here.',None,f'<div class="hero-actions"><a class="btn btn-gold" href="/">Back to home {ARR}</a><a class="btn btn-line" href="/contact/">Contact</a></div>')
page('/404','Page not found | Five Part Leaf','Page not found','',nf)
open(os.path.join(OUT,'robots.txt'),'w').write('User-agent: *\nDisallow: /\n')
import json
json.dump({"cleanUrls":True,"trailingSlash":True,"headers":[{"source":"/(.*)","headers":[{"key":"X-Robots-Tag","value":"noindex, nofollow, noarchive"}]},{"source":"/assets/(.*)","headers":[{"key":"Cache-Control","value":"public, max-age=31536000, immutable"}]}]},open(os.path.join(OUT,'vercel.json'),'w'),indent=1)
print('built')
