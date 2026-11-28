import sys
from playwright.sync_api import sync_playwright
base=sys.argv[1]; pages=sys.argv[2].split(','); prefix=sys.argv[3]; tags=(sys.argv[4] if len(sys.argv)>4 else 'desktop,mobile').split(',')
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True,args=["--no-sandbox"])
    for w,h,tag in [(1440,900,'desktop'),(390,844,'mobile')]:
        if tag not in tags: continue
        ctx=b.new_context(viewport={"width":w,"height":h},device_scale_factor=1, is_mobile=(w<500), has_touch=(w<500))
        pg=ctx.new_page()
        errs=[]; pg.on("console",lambda m: errs.append(m.text) if m.type=="error" else None); pg.on("pageerror",lambda e: errs.append(str(e)))
        for path in pages:
            pg.goto(base+path,wait_until="networkidle",timeout=60000); pg.wait_for_timeout(1200)
            H=pg.evaluate("document.body.scrollHeight"); y=0
            while y<H:
                pg.evaluate(f"window.scrollTo(0,{y})"); pg.wait_for_timeout(160); y+=h//2; H=pg.evaluate("document.body.scrollHeight")
            pg.wait_for_timeout(2200); pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(2000)
            name=(path.strip('/').replace('/','-') or 'home')
            pg.screenshot(path=f"{prefix}{name}-{tag}.png",full_page=True)
            print(tag,path,H,errs[-3:]); errs.clear()
        ctx.close()
    b.close()
