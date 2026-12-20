import re,os,json
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; P=os.environ.get('PHOTOS','/home/claude/rb/p2/')
css=re.search(r'<style>(.*?)</style>',open(R+'demo/index.html').read(),re.S).group(1)
head=open(R+'demo/index.html').read().split('<style>')[0]
MM='https://wa.me/66949937880'  # WhatsApp, never Messenger (R153, 21 Dec 2026)
B=json.load(open(R+'tools/bands.json'))
LOW={'rent-35k-55k':'35K to 50K','rent-60k-80k':'50K to 100K','rent-125k-plus':'100K plus'}
extra="""
.cta2{margin:26px 20px 6px;padding:22px 20px;background:#fff;border:1px solid #ddd5ca}
.cta2 h3{font:400 28px/1.08 IS,serif;margin-bottom:8px}.cta2 p{font-size:14px;color:#4a4a4a;margin-bottom:16px}
.note{font-size:12px;color:#8a857d;padding:10px 20px 0}
@media(min-width:760px){.cta2{margin:30px 32px 6px}.note{padding:10px 32px 0}}
"""
for slug,(band,units) in B.items():
    d=R+slug+'/'; os.makedirs(d,exist_ok=True)
    us=''
    for k,(f,n,a,p,s) in enumerate(units):
        fn=f'u{k+1}.jpg'
        if os.path.exists(P+f): im=Image.open(P+f).convert('RGB'); im.thumbnail((1400,1400)); im.save(d+fn,quality=86)
        us+=f'<section class=u><div class=main style="background-image:url({fn})"></div><div class=ub><div class=nm>{n}</div><div class=ln><span class=ar>{a}</span><span class=pr>{p}<small>/ month</small></span></div><div class=facts>{s}</div></div></section>'
    html=f"""{head}<style>{css}{extra}</style></head><body>
<header class="nav"><a class="brand" href="/"><img src="/assets/mark-white.png" alt="Acre Real Estate">ACRE REAL ESTATE</a></header>
<div class="hero" style="background-image:url(u1.jpg)"><div class="for">Renting in Bangkok</div><h1>What {LOW[slug]} can look like</h1></div>
<div class="brief"><div><small>Budget</small>{band}</div><div><small>Favourites</small>{len(units)} homes</div></div>
<p class="intro">A few favourites from my search. Tell me your move in date and area, and I pick 5 homes just for you by tomorrow, free.</p>
<main id="units">{us}</main>

<div class="cta2"><h3>Get your 5 picks</h3><p>Not happy with them? I send 5 more. Moving later? I keep sending new picks until you find the one.</p><a class="btn" href="{MM}">Message Jason</a></div>
<footer class="ft"><div class="brand"><img src="/assets/mark-white.png" alt="Acre Real Estate">ACRE REAL ESTATE</div><p>Over the last 2 years I have helped 72 foreigners settle into a new home in Bangkok.</p><p>English, 中文 or ไทย.</p>
<div class="ct"><a href="{MM}">WhatsApp 094 993 7880</a><a href="https://instagram.com/acre.bangkok">Instagram acre.bangkok</a><a href="https://line.me/R/ti/p/@194ecehr">LINE @194ecehr</a><span>WeChat jasonbkk8</span><span style="color:#8a857d;font-weight:400;margin-top:8px">Acre Real Estate, Bangkok</span></div></footer>
<div class="bar"><a href="{MM}">Get your 5 picks</a></div></body></html>"""
    open(d+'index.html','w').write(html)
print('ok')
