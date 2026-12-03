import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(ROOT,"shots"),exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
JS="""()=>[...document.querySelectorAll('.wrap.two,.two')].map(t=>{const k=[...t.children];return k.map(c=>{const h=c.querySelector('h2,h3');const r=c.getBoundingClientRect();return {top:Math.round(r.top+scrollY),h:h?Math.round(h.getBoundingClientRect().top+scrollY):null,bot:Math.round(r.bottom+scrollY),w:Math.round(r.width),last:Math.round((c.lastElementChild||c).getBoundingClientRect().bottom+scrollY)}})})"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w in (1366,390):
            pg=await b.new_page(viewport={'width':w,'height':900})
            for n in ['index','registration','agenda','venues','organizers','sponsors','previous-workshops']:
                await pg.goto('file://'+ROOT+f'/{n}.html')
                await pg.wait_for_timeout(200)
                r=await pg.evaluate(JS)
                for i,t in enumerate(r):
                    print(w,n,i,t)
        await b.close()
asyncio.run(main())
