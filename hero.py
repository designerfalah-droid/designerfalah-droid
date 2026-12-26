from pathlib import Path
from html import escape
import os,base64,json,re,subprocess
os.chdir(Path(__file__).resolve().parent)
user='designerfalah-droid'
def fetch(url,cache):
    if os.getenv('LOCAL_DATA'):
        return Path('../'+cache).read_text(encoding='utf8')
    return subprocess.check_output(['curl','-fsSL','--retry','3',url]).decode()
def rect(x,y,w,h,c,r=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="{r}"/>'
blue='#50cfff'
white='#ecf8ff'
muted='#aac4ed'
def label(x,y,s,size=16,c=white):
    return f'<text x="{x}" y="{y}" font-family="monospace" font-size="{size}" fill="{c}">{escape(str(s))}</text>'
def panel(name,h,body):
    Path(name+'.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {h}" width="900" height="{h}">'+rect(0,0,900,h,'#163577',14)+rect(1,1,898,h-2,'#040c25',13)+body+'</svg>',encoding='utf8')
def hero():
    photo=base64.b64encode(Path('city.jpg').read_bytes()).decode()
    face=base64.b64encode(Path('portrait.png').read_bytes()).decode()
    b="""<style>
    @media (prefers-reduced-motion:no-preference){
    .city{animation:pan 16s ease-in-out infinite alternate}
    @keyframes pan{from{transform:translateX(0)}to{transform:translateX(-20px)}}
    .light{animation:lit 5s steps(1) infinite}
    @keyframes lit{0%,69%{opacity:.1}70%,94%{opacity:.95}}
    .water{animation:ripple 2.8s ease-in-out infinite alternate}
    @keyframes ripple{from{transform:translate(-4px,0);opacity:.08}to{transform:translate(5px,1px);opacity:.85}}
    .car{animation:drive 6s linear infinite}
    @keyframes drive{0%,100%{opacity:0}10%,90%{opacity:1}to{transform:translate(123px,-2px)}}
    .beacon{animation:pulse 2.4s ease-in-out infinite}
    @keyframes pulse{0%,100%{opacity:.1}50%{opacity:1}}
    }</style><g class="city"><g transform="translate(0 -8) scale(1.025)">"""
    b+=f'<image width="900" height="300" href="data:image/jpeg;base64,{photo}"/>'
    import random
    rng=random.Random(29)
    for x,y,w in [(44,236,15),(382,237,10),(408,227,11),(487,219,10),(508,216,10),(541,198,23),(582,170,28)]:
        for _ in range(10):
            b+=f'<g class="light" opacity=".3" style="animation-delay:-{rng.random()*5:.2f}s">'+rect(x+rng.randrange(w),y+4*rng.randrange((245-y)//4),3,1.7,'#b3faff')+'</g>'
    for i,(x,y) in enumerate([(458,193),(514,180),(553,186),(611,137),(325,245)]):
        b+=f'<g class="beacon" style="animation-delay:-{i*.51}s"><circle cx="{x}" cy="{y}" r="5" fill="#48dfff" opacity=".36"/><circle cx="{x}" cy="{y}" r="2" fill="white"/></g>'
    for i in range(5):
        b+=f'<g class="car" style="animation-delay:-{i*1.34}s;animation-duration:{5+i*.5}s">'+rect(234,266,9,1.6,blue)+rect(240,265,4,2,white)+'</g>'
    for x in [37,64,153,203,254,325,416,438,459,478,505,526,554,599,616,652]:
        for j in range(6):
            b+=f'<g class="water" opacity=".35" style="animation-delay:-{rng.random()*6:.2f}s;animation-duration:{rng.uniform(1,2.5):.2f}s">'+rect(x-rng.randrange(3,10),278+j*3.6,rng.randrange(4,17),1.6,rng.choice([blue,white,'#248aff']))+'</g>'
    b+='</g></g>'
    from art import portrait,wordmark
    b+=portrait(face)
    b+='<style>@media(prefers-reduced-motion:no-preference){.row{animation:shift 6s steps(1) infinite}.meteor{animation:fall 7s linear infinite}@keyframes fall{0%{opacity:0}5%{opacity:1}14%,100%{opacity:0;transform:translate(-155px,78px)}}@keyframes shift{0%,82%,85%,89%,100%{transform:none}83%,87%{transform:translateX(8px);opacity:.7}84%,88%{transform:translateX(-7px)}}}</style>'
    for x,y,delay in [(400,10,0),(560,60,3),(252,7,5)]:
        b+=f'<path class="meteor" opacity="0" style="animation-delay:-{delay}s" fill="#aaf6ff" d="M{x} {y}l45 -21 -43 24h-3z"/>'
    panel('banner',300,b+wordmark())
hero()
