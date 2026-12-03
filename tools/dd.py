import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(ROOT,"shots"),exist_ok=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1366,'height':500})
    pg.goto('file://'+ROOT+'/venues.html');pg.wait_for_timeout(2500)
    pg.hover('.naml .menu .ddt');pg.wait_for_timeout(300);pg.screenshot(path='shots/dd.png')
    m=b.new_page(viewport={'width':390,'height':900});m.goto('file://'+ROOT+'/venues.html');m.wait_for_timeout(2500)
    m.click('.mnav summary');m.wait_for_timeout(300);m.screenshot(path='shots/mm.png');b.close()
