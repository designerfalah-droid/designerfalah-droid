from pathlib import Path
from html import escape
from random import Random
import base64

bg='#090e17'
line='#253345'
fg='#e7f2ff'
dim='#94abc6'
blue='#348aff'
sky='#64caff'
cyan='#82ecff'
shade='#101e32'

def box(x,y,w,h,c,r=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>'
def txt(x,y,s,z=17,c=fg,b=500,align='start'):
    return f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{z}" fill="{c}" font-weight="{b}" font-family="Consolas,DejaVu Sans Mono,monospace">{escape(str(s))}</text>'
def path(d,c,sw=2):
    return f'<path fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-width="{sw}" stroke="{c}" d="{d}"/>'
def group(x,y,body):
    return f'<g transform="translate({x} {y})">{body}</g>'
def fx(name,s,delay=0):
    return f'<g class="{name}" style="animation-delay:{delay:.3f}s">{s}</g>'
def enc(name):
    return base64.b64encode(Path(name).read_bytes()).decode()
def header(x,y,s):
    return txt(x,y,'$',21,sky,700)+txt(x+24,y,s,20,fg,700)
def panel(x,y,w,h):
    return box(x,y,w,h,line,9)+box(x+1,y+1,w-2,h-2,bg,8)
def save(name,h,b,css='',w=900,frame=True):
    css+="""
    .blink{animation:blink 2.6s ease-in-out infinite}
    @keyframes blink{0%,100%{opacity:.45}50%{opacity:1}}
    .cursor{animation:caret 1.1s steps(1) infinite}
    @keyframes caret{50%{opacity:0}}
    .entry{animation:enter 11s cubic-bezier(.2,.7,.2,1) infinite}
    @keyframes enter{0%,3%,100%{opacity:0;transform:translateY(8px)}8%,94%{opacity:1;transform:translateY(0)}97%{opacity:0;transform:translateY(-4px)}}
    .rise{animation:rise 11s ease-in-out infinite;transform-box:fill-box;transform-origin:center bottom}
    @keyframes rise{0%,4%,100%{transform:scaleY(.02);opacity:0}10%,92%{transform:scaleY(1);opacity:1}97%{transform:scaleY(.04);opacity:.1}}
    """
    head=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><style>@media(prefers-reduced-motion:no-preference){{{css}}}</style>'
    Path(name+'.svg').write_text(head+(panel(0,0,w,h) if frame else '')+b+'</svg>',encoding='utf8')

def hero():
    # The two portraits meet on the same diagonal. No empty frame on load.
    css="""
    .hi{animation:hi 11s linear infinite}
    .bits{animation:bits 11s linear infinite}
    @keyframes hi{
      0%,38%,58%,100%{opacity:1;clip-path:polygon(0 0,0 0,0 0,0 0)}
      46%,49%{opacity:1;clip-path:polygon(0 0,200% 0,0 200%,0 0)}}
    @keyframes bits{
      0%,38%,58%,100%{clip-path:polygon(-101% 100%,100% -101%,100% 100%)}
      46%,49%{clip-path:polygon(100% 100%,100% 100%,100% 100%)}}
    .scan{animation:diagonal 11s linear infinite}
    @keyframes diagonal{
      0%,38%,58%,100%{opacity:0;transform:translateX(-275px)}
      40%,44%,51%,56%{opacity:.85}
      46%,49%{opacity:0;transform:translateX(275px)}}
    .letter{animation:digit 11s ease-out infinite}
    @keyframes digit{0%,37%,62%,100%{opacity:1}41%,59%{opacity:.055}}
    .random{animation:noise 11s steps(1) infinite}
    @keyframes noise{0%,37%,62%,100%{opacity:0}39%,46%,54%{opacity:.9}42%,49%,59%{opacity:.22}44%,52%,56%{opacity:.56}}
    .ticker{animation:ticker 11s linear infinite}
    @keyframes ticker{0%,58%{opacity:0;transform:translateX(0)}59%{opacity:1}69%{opacity:1;transform:translateX(560px)}70%,100%{opacity:0;transform:translateX(560px)}}
    """
    b='''<defs>
    <radialGradient id="halo"><stop stop-color="#10489a"/><stop offset="1" stop-color="#081628"/></radialGradient>
    <pattern id="matrix" width="3.75" height="3.75" patternUnits="userSpaceOnUse"><path d="M0 0H3.75M0 0V3.75" stroke="#020c21" stroke-width=".8"/></pattern>
    <clipPath id="avatar"><rect width="248" height="244" rx="5"/></clipPath>
    <filter id="blue" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values=".28 .18 .04 0 -.025 .15 .58 .24 0 0 .32 .51 .73 0 .035 0 0 0 1 0"/></filter>
    <linearGradient id="led" x2="0" y2="1"><stop stop-color="#83eaff"/><stop offset=".5" stop-color="#389bff"/><stop offset="1" stop-color="#2368ff"/></linearGradient>
    </defs>'''
    pix=enc('pixel.png')
    photo=enc('portrait.png')
    face=box(0,0,248,244,'url(#halo)')
    face+=f'<g class="hi" opacity="0"><image x="-12" y="-7" width="272" height="272" filter="url(#blue)" href="data:image/png;base64,{photo}"/></g>'
    face+=f'<g class="bits"><image x="-22" y="5" width="292" height="292" href="data:image/png;base64,{pix}"/>'+box(0,0,248,244,'url(#matrix)')+'</g>'
    rng=Random(62)
    dust=''.join(box(x,248-x+rng.randrange(-14,14),4,4,rng.choice([sky,blue,cyan])) for x in range(-270,520,5))
    face+='<g opacity="0" class="scan">'+dust+'</g>'
    b+=group(14,14,'<g clip-path="url(#avatar)">'+face+'</g>')
    font={'R':[30,17,17,30,20,18,17],'A':[14,17,17,31,17,17,17],'F':[31,16,16,30,16,16,16],'L':[16,16,16,16,16,16,31],'H':[17,17,17,31,17,17,17]}
    # Eight five-column letters plus a word gap.
    x=0
    title=''
    for ch in 'RAFA FALAH':
        if ch==' ':
            x+=2
            continue
        for k in range(5):
            live=''
            for j,row in enumerate(font[ch]):
                if row & (16>>k):
                    live+=box((x+k)*10,j*12,8.6,10,['#82e4ff','#5dccff','#44b4ff','#349fff','#2d8cff','#2f7bff','#346cff'][j],1.5)
            title+=fx('letter',live,(x+k)*.013)
        x+=6
    cols=x-1
    left=round((1148-cols*10)/2)
    b+=box(left-10,24,cols*10+19,111,'#071221',5)
    grid=''
    for k in range(cols):
        for j in range(9):
            grid+=box(k*10,j*12,8.6,10,'#0d2039',1.5)
    for i in range(13):
        cells=''
        for k in range(cols):
            for j in range(9):
                if rng.randrange(13)==0:
                    cells+=box(k*10,j*12,8.6,10,rng.choice([blue,sky,'#175de4','#133c93']),1.5)
        grid+=f'<g class="random" opacity="0" style="animation-delay:{i*.049:.3f}s">{cells}</g>'
    b+=group(left,27,grid)+group(left,39,title)+group(left,39,'<g class="ticker" opacity="0">'+box(0,0,4,82,cyan)+'</g>')
    b+=txt(574,174,'Frontend developer',22,fg,700,'middle')
    b+=txt(574,204,'I built Life Dashboard for focused study sessions.',16,'#afc7df',500,'middle')
    b+=txt(574,240,'@designerfalah-droid',16,sky,600,'middle')+fx('cursor',box(681,237,9,3,sky))
    save('banner',272,b,css)
