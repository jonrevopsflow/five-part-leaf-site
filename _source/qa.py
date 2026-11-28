import sys,json
from playwright.sync_api import sync_playwright
base=sys.argv[1]; outdir=sys.argv[2]; widths=[int(x) for x in sys.argv[3].split(',')]
pages=sys.argv[4].split(',') if len(sys.argv)>4 else None
PAGES=pages or ['/','/about/','/approach/','/services/','/services/leadership-assessments/','/services/strategic-advisory/','/services/facilitator-certification/','/services/event-speaking/','/resources/books-workbooks/','/resources/printed-kits/','/pricing/','/perspectives/','/perspectives/leadership-strengths-you-havent-discovered/','/perspectives/the-cost-of-misalignment/','/perspectives/the-missing-piece-in-your-leadership-team/','/contact/','/404-check/']
HIDDEN="""()=>{const r=[];document.querySelectorAll('main *').forEach(e=>{const cs=getComputedStyle(e);if(e.children.length>3)return;const b=e.getBoundingClientRect();if(b.width<2||b.height<2)return;if(parseFloat(cs.opacity)<0.05&&!e.closest('[aria-hidden=true]')&&(e.textContent||'').trim().length>0)r.push(e.tagName+'.'+e.className+':'+(e.textContent||'').trim().slice(0,40))});return r.slice(0,8)}"""
OVER="""()=>{const W=document.documentElement.clientWidth;const r=[];document.querySelectorAll('body *').forEach(e=>{const b=e.getBoundingClientRect();if(b.right>W+1&&getComputedStyle(e).position!=='fixed'&&!e.closest('.marquee,.hero-leaf,.cta-leaf,[data-drift],.ftr-word'))r.push(e.tagName+'.'+e.className)});return r.slice(0,5)}"""
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True,args=["--no-sandbox"])
    for mode in ['reduce','no-preference']:
      for w in widths:
        ctx=b.new_context(viewport={"width":w,"height":900 if w>500 else 844},device_scale_factor=1,reduced_motion=mode, is_mobile=w<500,has_touch=w<500)
        pg=ctx.new_page(); errs=[]
        pg.on("pageerror",lambda e: errs.append(str(e)))
        for path in PAGES:
            pg.goto(base+path,wait_until="networkidle",timeout=60000); pg.wait_for_timeout(800)
            H=pg.evaluate("document.body.scrollHeight"); y=0; vh=pg.viewport_size['height']
            while y<H:
                pg.evaluate(f"window.scrollTo(0,{y})"); pg.wait_for_timeout(120 if mode=='reduce' else 220); y+=vh//2; H=pg.evaluate("document.body.scrollHeight")
            pg.wait_for_timeout(2500)
            name=(path.strip('/').replace('/','-') or 'home'); name='404' if name=='404-check' else name
            if mode=='no-preference':
                hid=pg.evaluate(HIDDEN)
                if hid: print('HIDDEN',w,path,hid)
            else:
                pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(500)
                ov=pg.evaluate(OVER)
                if ov: print('OVERFLOW',w,path,ov)
                pg.screenshot(path=f"{outdir}/{name}-{w}.png",full_page=True)
            if errs: print('ERR',w,path,errs); errs.clear()
        ctx.close()
    b.close()
print('qa done')
