import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(ROOT,"shots"),exist_ok=True)
import asyncio,sys
from playwright.async_api import async_playwright
F=next((p for p in [os.path.join(ROOT,'node_modules','@fontsource'),'/home/claude/fonts/node_modules/@fontsource'] if os.path.isdir(p)),'')
css="".join([f"@font-face{{font-family:'Bebas Neue';font-weight:400;src:url(file://{F}/bebas-neue/files/bebas-neue-latin-400-normal.woff2)}}"]+
 [f"@font-face{{font-family:'Barlow';font-weight:{w};src:url(file://{F}/barlow/files/barlow-latin-{w}-normal.woff2)}}" for w in (400,500,600,700)]+
 [f"@font-face{{font-family:'IBM Plex Mono';font-weight:{w};src:url(file://{F}/ibm-plex-mono/files/ibm-plex-mono-latin-{w}-normal.woff2)}}" for w in (400,500,600)])
async def main():
    args=sys.argv[1:];sizes=[(1366,'d'),(390,'m')]
    if args and args[0]=='--fhd': args=args[1:];sizes=[(1920,'f')]
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,tag in sizes:
            pg=await b.new_page(viewport={'width':w,'height':1080 if tag=='f' else 900})
            for name in args:
                await pg.goto('file://'+ROOT+f'/{name}.html')
                await pg.add_style_tag(content=css+'.naml .boot{display:none!important}')
                await pg.evaluate('document.fonts.ready')
                await pg.wait_for_timeout(500)
                await pg.screenshot(path=ROOT+f'/shots/{name}-{tag}.png',full_page=True)
                sw=await pg.evaluate('document.documentElement.scrollWidth')
                if sw>w: print('OVERFLOW',name,tag,sw)
        await b.close()
asyncio.run(main())
