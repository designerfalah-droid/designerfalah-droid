from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
import hero
from dashboard import *

def project_card(name,title,description,tags,timer=False):
    accent=gold if timer else lilac
    backdrop='#081a36' if timer else '#141536'
    b=box(1,1,440,113,backdrop,12)+box(1,99,440,16,backdrop)
    rng=random.Random(15+int(timer))
    for i in range(34):
        x=rng.randrange(14,424)
        if 120<x<325:continue
        y=rng.randrange(12,102)
        c=rng.choice([accent,soft,cyan])
        b+=fx('blink',box(x,y,3,3,c) if i%4 else path(f'M{x} {y-4}v8m-4 -4h8',c,1.5),-i*.65)
    if timer:
        b+=box(192,10,60,6,ink)+box(213,9,17,8,gold)+box(218,17,7,8,gold)
        b+=dot(221,63,44,gold)+dot(221,63,39,ink)
        for i in range(12):
            b+=f'<g transform="rotate({i*30} 221 63)">'+box(220,28,2,5,gold)+'</g>'
        b+=path('M221 43v20l-12 8',ice,4)
        b+='<g class="hand">'+path('M221 68V34',orange,2)+'</g>'+dot(221,63,4,orange)
        for j,w in enumerate([36,54,43]):
            b+=fx('hop',box(109,43+j*17,w,6,cyan,2),-j*.45)
            b+=path(f'M97 {45+j*17}l3 3 6 -7',mint,2)
        for j in range(3):
            b+=box(287+j*15,78-j*12,10,12+j*12,['#3576d4',cyan,mint][j],2)
    else:
        b+=box(138,15,166,87,lilac,6)+box(141,18,160,81,ink,4)
        for i,c in enumerate([orange,gold,mint]):
            b+=dot(151+i*9,25,2.6,c)
        b+=box(141,32,160,1,'#354267')+box(150,41,59,48,'#25306c',2)
        b+=fx('hop',dot(190,54,8,gold))
        b+='<path fill="#8075f8" d="M150 89V76h8V65h10V54h8v9h7v10h8v-6h8v9h10v13Z"/>'
        b+='<path fill="#3851bb" d="M150 89v-6h11v-7h12v5h10v-8h8v-7h8v8h10v15Z"/>'
        for i,w in enumerate([64,43,58,35]):
            b+=box(221,43+9*i,w,4,[ice,lilac,cyan,soft][i],2)
        b+=box(221,82,33,7,lilac,2)
        b+=fx('hop','<path d="M253 67l5 23 5 -7 8 10 4 -4 -8 -10 8 -2Z" fill="white" stroke="#132448" stroke-width="2"/>')
    b+=txt(22,148,title,23,ice,700)+path('M398 149l16 -16m-13 0h13v13',accent,2.5)
    b+=txt(22,176,description,16,soft)
    x=22
    for tag in tags:
        c=colors[tag]
        w=37+9*len(tag)
        b+=box(x,195,w,26,'#13213b',6)+dot(x+13,208,4,c)+txt(x+24,213,tag,14,c,700)
        x+=w+8
    save(name,240,b,'.hand{transform-origin:221px 63px;animation:turn 12s steps(60) infinite}@keyframes turn{to{transform:rotate(360deg)}}',442)

def timeline(items):
    b=header(26,40,'git log --oneline')+txt(870,39,'main',17,soft,600,'end')
    b+=path('M40 73v83','#395994',2)
    for i,(day,name,kind,c) in enumerate(items):
        y=78+i*39
        b+=dot(40,y,8,ink)+fx('blink',dot(40,y,7,c),-i*.6)+dot(40,y,3,ice)
        b+=txt(61,y+6,day,17,soft)+txt(203,y+6,kind,17,c,700)+txt(310,y+6,name,18,ice)
        if i==0:
            b+=box(760,65,113,26,'#10353d',5)+txt(816,84,'latest',16,mint,600,'middle')
    save('log',192,b)

projects=render()
urls={r['name']:r for r in projects}
portfolio=urls['Tugas-portofolio']
life=urls['CodingCamp-27July26-Rafa-Falah-Labib']
events=[(r['pushed_at'][:10],title,'push',color) for r,title,color in [(portfolio,'Developer Portfolio',lilac),(life,'Life Dashboard',gold)]]
events.append((life['created_at'][:10],'Coding Camp repository','create',cyan))
timeline(sorted(events,reverse=True))
project_card('portfolio','Developer Portfolio','Projects, certificates and education',['HTML','CSS'])
project_card('life','Life Dashboard','Focus timer, tasks and quick links',['JavaScript','HTML','CSS'],True)
b=header(27,37,'ls projects/ '+ ' ')+txt(868,36,'02',17,soft,600,'end')
for i in range(17):
    b+=fx('blink',box(640+i*11,23,7,14,[lilac,cyan,mint][i//6],1),-i*.12)
save('projects',58,b)
md=['[![Rafa Falah Labib — Open the interactive skyline](banner.svg)](https://designerfalah-droid.github.io/designerfalah-droid/)',
    '[**Play with the skyline ↗**](https://designerfalah-droid.github.io/designerfalah-droid/) · Move your cursor to switch between portraits.',
    '<details open>\n<summary>Recent activity</summary>\n\n![Recent repository activity](log.svg)\n\n</details>',
    '![GitHub stats and languages by bytes](stats.svg)',
    '![Contribution calendar](calendar.svg)',
    '![Selected projects](projects.svg)',
    f'<a href="{portfolio["html_url"]}"><img src="portfolio.svg" width="49%" alt="Developer Portfolio"></a> <a href="{life["html_url"]}"><img src="life.svg" width="49%" alt="Life Dashboard"></a>',
    f'[![View all repositories](footer.svg)]({base}?tab=repositories)']
Path('README.md').write_text('\n\n'.join(md)+'\n',encoding='utf8')
