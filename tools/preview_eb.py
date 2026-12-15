"""Early Bird preview: copies the built pages into preview/early-bird/ and adds
a top countdown banner on every page plus a countdown and price block on
Registration. Prices from the Paperform form. Run after build.py."""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "preview" / "early-bird"
PAGES = ["index", "registration", "agenda", "venues", "attendance-info", "organizers", "sponsors"]
END = "2027-02-19T23:59:59-12:00"

CSS = """<style>
.naml .ebbar{background:#013A40;border-bottom:1px solid rgba(255,255,255,.1);padding:0 max(5vw,16px)}
.naml .ebbar .in{max-width:1200px;margin:0 auto;display:flex;align-items:center;gap:28px;min-height:62px}
.naml .ebbar .msg{flex:1;display:grid;align-items:center;min-width:0}
.naml .ebbar .sl{grid-area:1/1;display:flex;align-items:center;gap:14px;transition:opacity .45s ease,transform .45s ease}
.naml .ebbar .jan{opacity:0;transform:translateY(10px);visibility:hidden}
.naml .ebbar.alt .dec{opacity:0;transform:translateY(-10px);visibility:hidden}
.naml .ebbar.alt .jan{opacity:1;transform:none;visibility:visible}
.naml .ebbar .tag{flex:none;font:500 11px/1 "IBM Plex Mono",monospace;letter-spacing:1.5px;text-transform:uppercase;background:var(--yellow);color:#013A40;padding:6px 9px;border-radius:3px;box-shadow:3px 3px 0 var(--coral)}
.naml .ebbar .tag.r{background:var(--coral);color:#fff;box-shadow:3px 3px 0 var(--yellow)}
.naml .ebbar .tx{margin:0;color:#E8F4F5;font-size:16px;line-height:1.35}
.naml .ebbar .tx strong{color:#fff;font-weight:600}
.naml .ebbar .cp{flex:none;display:inline-flex;align-items:center;gap:10px;background:transparent;border:1px dashed var(--yellow);border-radius:4px;padding:6px 10px;cursor:pointer;font:500 14px "IBM Plex Mono",monospace;color:var(--yellow);letter-spacing:1px}
.naml .ebbar .cp span{font:600 12px Barlow,sans-serif;letter-spacing:.5px;color:#013A40;background:var(--yellow);border-radius:2px;padding:3px 7px;text-transform:uppercase}
.naml .ebbar .cp:hover{border-style:solid}
.naml .ebbar .clock{flex:none;display:flex;align-items:center;gap:14px;padding-left:28px;border-left:1px solid rgba(255,255,255,.15)}
.naml .ebbar .clock small{font:500 11px/1.3 "IBM Plex Mono",monospace;letter-spacing:1.5px;text-transform:uppercase;color:#9fc9cd;text-align:right}
.naml .ebbar .t{display:flex;align-items:baseline;gap:4px}
.naml .ebbar .t b{font:400 28px/1 "Bebas Neue",sans-serif;color:#fff;font-variant-numeric:tabular-nums;min-width:1.1em;text-align:right}
.naml .ebbar .t b:first-child{color:var(--yellow)}
.naml .ebbar .t i{font:400 12px "IBM Plex Mono",monospace;font-style:normal;color:#9fc9cd;margin-right:8px}
.naml .ebbar .t i:last-child{margin-right:0}
.naml .ebbar .dots{display:none;flex-direction:column;gap:5px}
.naml .ebbar.ref .dots{display:flex}
.naml .ebbar .dots i{width:6px;height:6px;border-radius:50%;background:rgba(255,255,255,.25);transition:background .3s}
.naml .ebbar .dots i.on{background:var(--yellow)}
.naml .ebbar.gone,.naml .ebB.gone{display:none}
.naml .ebB{display:grid;grid-template-columns:1fr 1fr;margin-bottom:34px;border-radius:8px;overflow:hidden;box-shadow:6px 6px 0 var(--yellow)}
.naml .ebB .l{background:#013A40;padding:28px 30px}
.naml .ebB .l small{display:block;font:500 13px "IBM Plex Mono",monospace;letter-spacing:1.5px;color:var(--yellow);margin-bottom:6px}
.naml .ebB .l h2{color:#fff;margin:0 0 16px;font-size:40px}
.naml .ebB .l .btn{margin-top:22px}
.naml .ebB .r{background:#fff;padding:24px 26px}
.naml .ebt{width:100%;border-collapse:collapse;font-size:16px}
.naml .ebt th{font:500 12px "IBM Plex Mono",monospace;letter-spacing:1px;text-transform:uppercase;color:#02565E;text-align:left;padding:10px 12px;border-bottom:2px solid #16929E}
.naml .ebt td{padding:10px 12px;border-bottom:1px solid #d5e8ea;color:#013A40}
.naml .ebt td b{color:#013A40}
.naml .ebs{font-size:14px;line-height:1.5;color:#3d5f63;margin:10px 0 0}
.naml .ebref{display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin-top:18px;padding:14px 16px;background:#FFF4DC;border:2px dashed var(--orange);border-radius:6px}
.naml .ebref p{margin:0;color:#013A40;font-size:15px;flex:1;min-width:200px}
.naml .ebref p strong{color:#013A40}
.naml .ebref small{display:block;font:500 11px "IBM Plex Mono",monospace;letter-spacing:1px;color:var(--coral-ink,#C2352D);margin-bottom:2px}
.naml .code{display:inline-flex;align-items:center;gap:8px;font:500 14px "IBM Plex Mono",monospace;color:#013A40;background:#fff;border:1px solid #013A40;border-radius:4px;padding:4px 4px 4px 10px}
.naml .code button{font:600 13px Barlow,sans-serif;background:#013A40;color:#FFC54B;border:0;border-radius:3px;padding:5px 10px;cursor:pointer}
.naml .pvnote a{color:#fff;text-decoration:underline}
.naml .pvnote{background:var(--coral);color:#fff;text-align:center;font:500 13px "IBM Plex Mono",monospace;padding:5px 10px;margin:0}
@media (max-width:900px){
.naml .ebbar .in{flex-direction:column;gap:10px;padding:12px 0;min-height:0}
.naml .ebbar .msg{width:100%}
.naml .ebbar .sl{justify-content:center;flex-wrap:wrap;gap:8px 10px;text-align:center}
.naml .ebbar .tx{font-size:14px}
.naml .ebbar .clock{border-left:0;padding-left:0;gap:10px}
.naml .ebbar .clock small{font-size:10px}
.naml .ebbar .t b{font-size:24px}
.naml .ebbar .dots{flex-direction:row}
.naml .ebB{grid-template-columns:1fr}
.naml .ebB .l{padding:22px 20px}.naml .ebB .l h2{font-size:32px}
.naml .ebB .cells{flex-wrap:nowrap;gap:6px}.naml .ebB .cell{min-width:0;flex:1;padding:8px 4px}
.naml .ebt{font-size:14px}.naml .ebt th,.naml .ebt td{padding:8px 6px}}
</style>"""

BAR = """<p class="pvnote">PREVIEW, not live. Sample referral code. <a href="?" data-mode="dec">December version</a> / <a href="?jan" data-mode="jan">January version (referral)</a></p>
<div class="ebbar" data-eb="%s"><div class="in">
<div class="msg">
<div class="sl dec"><span class="tag">Early Bird</span><p class="tx"><strong>Rates end February 19.</strong> Register now and save.</p></div>
<div class="sl jan"><span class="tag r">Refer a friend</span><p class="tx">Invite a colleague and you <strong>both save $50</strong></p><button type="button" class="cp" data-copy="NAML-FRIEND50">NAML-FRIEND50<span>Copy</span></button></div>
</div>
<span class="dots" aria-hidden="true"><i class="on"></i><i></i></span>
<div class="clock"><small>Early Bird<br>ends in</small><div class="t" aria-label="Time left until Early Bird ends"><b data-u="d">00</b><i>d</i><b data-u="h">00</b><i>h</i><b data-u="m">00</b><i>m</i><b data-u="s">00</b><i>s</i></div></div>
</div></div>""" % END

BLOCK = """<div class="ebB" data-eb="%s"><div class="l"><small>EARLY BIRD ENDS FEBRUARY 19</small><h2>Save $100 on Industry and Academic</h2>
<div class="cells"><div class="cell"><b data-u="d">00</b><i>days</i></div><div class="cell"><b data-u="h">00</b><i>hours</i></div><div class="cell"><b data-u="m">00</b><i>minutes</i></div><div class="cell"><b data-u="s">00</b><i>seconds</i></div></div>
<a class="btn pri" href="#register">Register now</a></div>
<div class="r"><table class="ebt"><tr><th>Category</th><th>Early Bird</th><th>Standard</th><th>At the door</th></tr>
<tr><td>Industry / Contractor</td><td><b>$595</b></td><td>$695</td><td>$795</td></tr><tr><td>Academic</td><td><b>$395</b></td><td>$495</td><td>$595</td></tr>
<tr><td>Student</td><td><b>$295</b></td><td>$295</td><td>$295</td></tr><tr><td>Government / Military</td><td colspan="3">Free</td></tr></table>
<p class="ebs">Early Bird rates are available for the first 200 registrants or until February 19, 2027, whichever comes first.</p>
<div class="ebref"><p><small>FROM JANUARY</small><strong>Refer a friend.</strong> Share this code with a colleague. You both get $50 off your registration.</p><span class="code">NAML-FRIEND50<button type="button" data-copy="NAML-FRIEND50">Copy code</button></span></div></div></div>""" % END

JS = r"""<script>
(function(){
  var boxes=document.querySelectorAll('[data-eb]');
  function pad(n){return (n<10?'0':'')+n}
  function tick(){
    for(var i=0;i<boxes.length;i++){
      var b=boxes[i], left=new Date(b.getAttribute('data-eb')).getTime()-Date.now();
      if(left<=0){b.classList.add('gone');continue}
      var v={d:Math.floor(left/864e5),h:pad(Math.floor(left%864e5/36e5)),m:pad(Math.floor(left%36e5/6e4)),s:pad(Math.floor(left%6e4/1e3))};
      var els=b.querySelectorAll('[data-u]');
      for(var j=0;j<els.length;j++){els[j].textContent=v[els[j].getAttribute('data-u')]}
    }
  }
  tick();setInterval(tick,1000);
  if(location.search.indexOf('jan')>-1){var bars=document.querySelectorAll('.ebbar');for(var k=0;k<bars.length;k++){bars[k].classList.add('ref')}
    setInterval(function(){for(var k=0;k<bars.length;k++){bars[k].classList.toggle('alt');var d=bars[k].querySelectorAll('.dots i');d[0].classList.toggle('on');d[1].classList.toggle('on')}},6000)}
  else{var r=document.querySelectorAll('.ebref small');for(var q=0;q<r.length;q++){r[q].textContent='FROM JANUARY (PREVIEW)'}}
  var links=document.querySelectorAll('a[href]');
  for(var a=0;a<links.length;a++){var h=links[a].getAttribute('href');if(location.search.indexOf('jan')>-1){if(/^[a-z-]+\.html(#.*)?$/.test(h)){links[a].setAttribute('href',h.replace('.html','.html?jan'))}}}
  document.addEventListener('click',function(e){var b=e.target.closest('[data-copy]');if(!b){return}
    var t=b.getAttribute('data-copy'),lab=b.querySelector('span')||b,old=lab.textContent;
    if(navigator.clipboard){navigator.clipboard.writeText(t)}
    lab.textContent='Copied';setTimeout(function(){lab.textContent=old},1500)});
})();
</script>"""

OUT.mkdir(parents=True, exist_ok=True)
for name in PAGES:
    html = (ROOT / f"{name}.html").read_text(encoding="utf-8")
    html = re.sub(r'(href|src)="assets/', r'\1="../../assets/', html)
    html = html.replace('content="index, follow"', 'content="noindex, nofollow"')
    if '<meta name="robots"' not in html:
        html = html.replace("</head>", '<meta name="robots" content="noindex, nofollow">\n</head>', 1)
    html = html.replace("</head>", CSS + "\n</head>", 1)
    html = html.replace('<header class="top">', BAR.split('\n',1)[0] + '\n  <header class="top">', 1)
    html = html.replace('</header>', '</header>\n' + BAR.split('\n',1)[1], 1)
    if name == "registration":
        html = html.replace('<div class="regform">', BLOCK + '\n    <div class="regform">', 1)
    html = html.replace("</body>", JS + "\n</body>", 1)
    (OUT / f"{name}.html").write_text(html, encoding="utf-8")
print("preview written to", OUT)
