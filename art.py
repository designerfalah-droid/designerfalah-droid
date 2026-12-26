from pathlib import Path
from html import escape
import base64,random

ice='#e5f5ff'
cyan='#51deff'
lilac='#ae91ff'
mint='#60f5bb'
orange='#ff9368'
gold='#ffda65'
soft='#a1b9dc'
ink='#070e21'
edge='#203358'
def box(x,y,w,h,c,r=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>'
def dot(x,y,r,c):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def txt(x,y,s,z=17,c=ice,b=500,align='start'):
    return f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{z}" fill="{c}" font-weight="{b}" font-family="Consolas,DejaVu Sans Mono,monospace">{escape(str(s))}</text>'
def path(d,c,sw=2):
    return f'<path fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-width="{sw}" stroke="{c}" d="{d}"/>'
def group(x,y,body):
    return f'<g transform="translate({x} {y})">{body}</g>'
def fx(name,s,delay=0):
    return f'<g class="{name}" style="animation-delay:{delay:.3f}s">{s}</g>'
def enc(name):
    return base64.b64encode(Path(name).read_bytes()).decode()
motion="""
.blink{animation:blink 2.6s ease-in-out infinite}
@keyframes blink{0%,100%{opacity:.32}50%{opacity:1}}
.hop{animation:hop 4s ease-in-out infinite}
@keyframes hop{0%,70%,100%{transform:translateY(0)}82%{transform:translateY(-4px)}}
.cursor{animation:cursor 1.15s steps(1) infinite}
@keyframes cursor{50%{opacity:0}}
.sweep{animation:sweep 6s linear infinite}
@keyframes sweep{0%{transform:translateX(-100px)}65%,100%{transform:translateX(920px)}}
.grow{transform-box:fill-box;transform-origin:bottom;animation:grow 9s ease-out infinite}
@keyframes grow{0%,100%{transform:scaleY(1)}86%{transform:scaleY(1)}90%{transform:scaleY(.1)}}
"""
def save(name,h,body,css='',w=900):
    bg=box(0,0,w,h,edge,14)+box(1,1,w-2,h-2,ink,13)
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><style>@media (prefers-reduced-motion:no-preference){{{motion+css}}}</style>{bg}{body}</svg>'
    Path(name+'.svg').write_text(svg,encoding='utf8')

def portrait(face):
    rng=random.Random(182)
    # Both layers share one staircase edge. The outgoing image stays one row behind.
    offsets=[rng.randrange(-3,4)*8 for i in range(34)]
    def boundary(y,top):
        points=['0px 0px','340px 0px'] if top else ['0px 350px','340px 350px']
        for j in range(33,-1,-1):
            h=y+offsets[j]
            points.extend([f'{10*j+10}px {h}px',f'{10*j}px {h}px'])
        return 'polygon('+','.join(points)+')'
    css=''
    for name,top in [('hi',False),('bits',True)]:
        css+=f'.{name}{{animation:{name} 10s steps(32,end) infinite}}@keyframes {name}{{'
        for times,y in [('0%,29%,95%,100%',-32),('45%,79%',352)]:
            css+=times+'{clip-path:'+boundary(y+(2 if top else 0),top)+';opacity:1}'
        css+='}'
    css+="""
    .spark{animation:materialize 10s steps(6) infinite}
    @keyframes materialize{
      0%,27%,34%,76%,84%,100%{opacity:0;transform:translate(0,0)}
      28%,78%{opacity:.85;transform:translate(var(--dx),-12px)}
      31%,81%{opacity:1;transform:translate(0,0)}
      33%,83%{opacity:.2;transform:translate(4px,9px)}}
    .glints{animation:glints 10s steps(1) infinite}
    @keyframes glints{0%,48%,93%,100%{opacity:0}50%,55%,66%,73%{opacity:.8}52%,60%,69%,75%{opacity:.13}}
    """
    grade='<defs><filter id="night" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values=".38 .20 .08 0 -.025 .12 .66 .22 0 0 .30 .44 .67 0 .037 0 0 0 1 0"/></filter></defs>'
    a=f'<g class="hi"><image x="0" y="0" width="340" height="340" filter="url(#night)" href="data:image/png;base64,{face}"/></g>'
    a+=f'<g class="bits" opacity="0"><image x="-9" y="13" width="366" height="366" href="data:image/png;base64,{enc("pixel.png")}"/></g>'
    for i in range(23):
        g=''
        for _ in range(10):
            x=rng.randrange(-11,12)*9+170
            y=14+12*i+rng.randrange(-9,10)
            g+=box(x,y,rng.choice([4,6,8,10]),rng.choice([4,7,9]),rng.choice([cyan,'#457dff','#c7fcff',lilac]))
        delay=i*.056
        # Reverse the order for the upward scan.
        css+=f'.burst{i}{{animation:emerge{i} 10s steps(5) infinite}}@keyframes emerge{i}{{'
        for t,dx in [(30.7+delay*10,24),(92.7-delay*10,-21)]:
            css+=f'{t-2:.2f}%{{opacity:0;transform:translate({dx}px,-9px)}}{t:.2f}%{{opacity:.98;transform:translate(0,0)}}{t+2:.2f}%{{opacity:0;transform:translate(-5px,6px)}}'
        css+='0%,100%{opacity:0}}'
        a+=f'<g class="burst{i}" opacity="0">{g}</g>'
    a+='<g class="glints" opacity="0">'+''.join(box(x,y,s,s,cyan) for x,y,s in [(70,74,5),(53,97,9),(65,193,4),(268,148,6),(284,130,8),(278,194,4)])+'</g>'
    return grade+'<style>@media (prefers-reduced-motion:no-preference){'+css+'}</style>'+group(565,7,a)

def wordmark():
    glyph=['11111 10000 11110 10000 10000 10000 10000','01110 10001 10001 11111 10001 10001 10001','10000 10000 10000 10000 10000 10000 11111','10001 10001 10001 11111 10001 10001 10001']
    rng=random.Random(42)
    b=txt(41,48,'~',20,mint)+txt(62,48,'/designerfalah-droid',18,'#b7d6ff')
    b+=fx('cursor',box(290,45,11,3,mint))
    css="""
    .letter{animation:digit 10s steps(6) infinite}
    @keyframes digit{0%,29%,38%,80%,89%,100%{transform:none;opacity:1}33%,84%{transform:translate(var(--sx),var(--sy));opacity:.12}}
    .noise{animation:noise 10s steps(4) infinite}
    @keyframes noise{0%,29%,38%,80%,89%,100%{opacity:0}33%,84%{opacity:.92}}
    """
    for j in range(7):
        for k,n in enumerate([0,1,2,1,3]):
            for i,v in enumerate(glyph[n].split()[j]):
                x=42+k*91+i*15
                y=73+j*13
                delay=rng.uniform(0,.48)
                if v=='1':
                    fill=['#ffffff','#def9ff','#acecff','#79dfff','#47bfff','#529cff','#788aff'][j]
                    b+=f'<g class="letter" style="--sx:{rng.randrange(-3,4)*7}px;--sy:{rng.randrange(-3,4)*6}px;animation-delay:{delay:.2f}s">'+box(x,y+3,13,11,'#2048b0',1)+box(x,y,13,11,fill,1)+'</g>'
                else:
                    b+=f'<g opacity="0" class="noise" style="animation-delay:{delay:.2f}s">'+box(x,y,13,11,rng.choice([lilac,cyan,'#2763f8','#6a98fe']),1)+'</g>'
    for x,w,color,code,label in [(42,109,orange,'5','HTML'),(162,94,cyan,'3','CSS'),(267,163,gold,'JS','JavaScript')]:
        badge=box(0,0,w,36,'#101d3a',7)+box(1,1,w-2,34,'#09142c',6)
        if code=='JS':
            logo=box(10,7,22,22,color,2)+txt(13,25,'JS',14,ink,900)
        else:
            logo=f'<path fill="{color}" d="M10 7h22l-2 20 -9 3 -9 -3Z"/>'+txt(21,24,code,17,ink,900,'middle')
        badge+=fx('hop',logo,-x*.007)+txt(41,24,label,17,ice,700)
        b+=group(x,188,badge)
    return '<style>@media(prefers-reduced-motion:no-preference){'+css+'}</style>'+b
