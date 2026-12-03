import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(ROOT,"shots"),exist_ok=True)
import re,glob,os,html.parser,collections,sys
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
issues=[]
class P(html.parser.HTMLParser):
    VOID={'area','base','br','col','embed','hr','img','input','link','meta','source','track','wbr','path','circle','rect','line','stop','use','ellipse','polygon'}
    def __init__(s):super().__init__();s.ids=collections.Counter();s.hrefs=[];s.imgs=[];s.stack=[];s.err=[]
    def handle_starttag(s,t,a):
        a=dict(a)
        if 'id' in a:s.ids[a['id']]+=1
        if t=='a':s.hrefs.append(a.get('href',''))
        if t=='img':s.imgs.append(a)
        if t not in s.VOID:s.stack.append(t)
    def handle_startendtag(s,t,a):
        a=dict(a)
        if 'id' in a:s.ids[a['id']]+=1
        if t=='img':s.imgs.append(a)
    def handle_endtag(s,t):
        if t in s.VOID:return
        if t in s.stack:
            while s.stack and s.stack[-1]!=t: s.err.append(f'unclosed <{s.stack.pop()}> before </{t}>')
            s.stack.pop()
        else: s.err.append(f'stray </{t}>')
pages={}
for f in sorted(glob.glob(root+'/*.html'))+sorted(glob.glob(root+'/wordpress/*.html')):
    p=P();p.feed(open(f).read());pages[f]=p
    rel=os.path.relpath(f,root)
    for i,c in p.ids.items():
        if c>1: issues.append(f'{rel}: duplicate id {i} x{c}')
    for e in p.err[:5]: issues.append(f'{rel}: {e}')
    for im in p.imgs:
        if 'alt' not in im: issues.append(f'{rel}: img without alt {im.get("src","")[:60]}')
for f,p in pages.items():
    if '/wordpress/' in f: continue
    rel=os.path.relpath(f,root)
    for h in p.hrefs:
        if h.startswith(('http','mailto:')) or not h: continue
        path,_,frag=h.partition('#')
        target=f if not path else os.path.join(root,path)
        if not os.path.exists(target): issues.append(f'{rel}: broken link {h}');continue
        if frag and target in pages and frag not in pages[target].ids: issues.append(f'{rel}: missing anchor #{frag} in {path or rel}')
print('\n'.join(issues) or 'NO ISSUES')
