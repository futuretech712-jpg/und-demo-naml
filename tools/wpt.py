import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(ROOT,"shots"),exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
async def main():
    blk=open(ROOT+'/wordpress/index.html').read()
    html='<!doctype html><html><head><meta charset=utf-8><style>body{font-family:serif}.wp-site-blocks{padding:20px;max-width:700px;margin:auto}</style></head><body class="admin-bar"><div class="wp-site-blocks"><main><div class="wp-block-post-content">'+blk+'</div></main></div></body></html>'
    open('/tmp/wpt.html','w').write(html)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await b.new_page(viewport={'width':1700,'height':900})
        msgs=[]
        pg.on('console',lambda m:msgs.append(m.text)); pg.on('pageerror',lambda e:msgs.append(str(e)))
        await pg.goto('file:///tmp/wpt.html')
        for t in (300,1500):
            await pg.wait_for_timeout(t)
            await pg.screenshot(path=ROOT+f'/shots/wpt-{t}.png')
        print(msgs)
        await b.close()
asyncio.run(main())
