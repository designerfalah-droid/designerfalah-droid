from art import *
import json, re, os, subprocess
from datetime import date,timedelta
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

owner='designerfalah-droid'
base='https://github.com/'+owner
api='https://api.github.com/users/'+owner
colors={'HTML':orange,'CSS':cyan,'JavaScript':gold,'Python':mint}
def get(url,file):
    if os.getenv('LOCAL_DATA'):
        return Path('../'+file).read_text(encoding='utf8')
    return subprocess.check_output(['curl','-fsSL','--max-time','30','--retry','2',url]).decode()

def header(x,y,command):
    return txt(x,y,'$',22,mint,700)+txt(x+25,y,command,21,ice,700)

def languages(r):
    return json.loads(get(r['url']+'/languages','languages-'+r['name']+'.json'))

def charts(values,langs):
    b=header(26,40,'git stats')+header(478,40,'code --languages')
    b+=box(449,24,1,199,edge)
    peak=max(1,*[v[0] for v in values])
    for i,(v,name,color) in enumerate(values):
        x=42+135*i
        cells=round(9*v/peak)
        for j in range(9):
            for k in range(5):
                b+=box(x+16*k,180-j*12,13,9,'#14213d',1)
        bars=''
        for j in range(cells):
            for k in range(5):
                bars+=box(x+16*k,180-j*12,13,9,color,1)
        b+=fx('grow',bars,-i*.18)+txt(x+38,73,v,25,color,700,'middle')+txt(x+38,217,name,16,soft,500,'middle')
    total=sum(langs.values())
    pct=0
    for i,(lang,v) in enumerate(langs.most_common()):
        color=colors.get(lang,lilac)
        prev=round(pct)
        pct+=100*v/total
        for n in range(prev,round(pct)):
            x,y=n%10,n//10
            b+=box(478+x*16,64+y*16,13,13,color,2)
        if i<5:
            y=92+44*i if len(langs)<=3 else 81+30*i
            b+=fx('blink',box(663,y-12,11,11,color,2),-.72*i)
            b+=txt(684,y,lang,16)+txt(874,y,f'{100*v/total:.1f}%',16,color,700,'end')
    b+='<clipPath id="tiles"><rect x="478" y="64" width="157" height="157"/></clipPath><g clip-path="url(#tiles)" opacity=".22">'+fx('sweep','<path fill="#fff" d="M-40 222L15 62h24L-16 222z"/>')+'</g>'
    save('stats',248,b)

def heat(days):
    b=header(27,40,'git log --graph')
    b+=txt(873,39,days[0][0]+'  /  '+days[-1][0],16,soft,500,'end')
    first=date.fromisoformat(days[0][0])
    offset=(first.weekday()+1)%7
    cols=(len(days)+offset+6)//7
    step=min(16,849//cols)
    start=(900-cols*step)//2
    last=-5
    for idx,(stamp,d) in enumerate(days):
        col,row=divmod(idx+offset,7)
        day=date.fromisoformat(stamp)
        x,y=start+col*step,85+row*16
        if day.day<=7 and col>=last+3 and col<cols-1:
            b+=txt(x,72,day.strftime('%b'),14,soft)
            last=col
        color=['#132342','#3860ed','#517aff',cyan,mint][int(d)]
        b+=box(x,y,step-3,13,color,2)
        if int(d):
            b+=fx('blink',box(x+3,y+3,step-9,7,ice,1),-col*.17)
    b+=txt(27,222,'Less',14,soft)
    for i,c in enumerate(['#132342','#3860ed','#517aff',cyan,mint]):
        b+=box(75+i*18,211,13,13,c,2)
    b+=txt(171,222,'More',14,soft)
    streak=best=0
    for _,d in days:
        streak=streak+1 if int(d) else 0
        best=max(best,streak)
    b+=txt(874,223,f'Longest streak   {best} day'+('s' if best!=1 else ''),16,mint,600,'end')
    b+='<clipPath id="window"><rect x="24" y="84" width="852" height="111"/></clipPath><g clip-path="url(#window)" opacity=".1">'+fx('sweep',box(0,85,10,110,cyan))+ '</g>'
    save('calendar',245,b)

def footer():
    b=box(0,0,900,92,'#06102a')
    rng=random.Random(27)
    for i in range(44):
        x=i*21
        h=rng.randrange(13,57)
        b+=box(x,91-h,19,h,'#112951')
        for j in range(0,h-6,8):
            b+=box(x+rng.choice([3,10]),97-h+j,5,3,rng.choice(['#2a5289','#23549c','#2162a5']))
    b+=box(0,74,900,3,'#385ebd')+box(0,78,900,2,cyan)
    train=''
    for k in range(4):
        x=65*k
        train+=box(x,57,63,16,'#b4eaff',3)+box(x,69,63,3,'#3677ff')
        for i in range(6):
            train+=box(x+4+i*10,60,7,6,'#103269' if i%3 else gold,1)
    train+=box(256,64,6,4,ice)+path('M135 56l7 -6 -9 -6h16',cyan,2)
    b+='<g class="train">'+train+'</g>'
    b+=box(19,11,310,38,ink,7)+header(32,38,'cd repositories/')+fx('cursor',box(275,34,10,3,mint))
    b+=box(719,12,155,32,ink,6)+txt(736,34,'View all',17,cyan,700)+path('M837 35l12 -12m-10 0h10v10',cyan,2)
    save('footer',92,b,'.train{animation:ride 13s linear infinite}@keyframes ride{from{transform:translateX(-270px)}to{transform:translateX(910px)}}')

def render():
    repos=json.loads(get(api+'/repos?per_page=100','repos.json'))
    cal=get(base.replace('github.com/','github.com/users/')+'/contributions','calendar.html')
    days=sorted(re.findall(r'data-date="([0-9-]+)"[^>]*data-level="([0-4])"',cal))
    total=sum(int(n.replace(',','')) for n in re.findall(r'>([0-9,]+) contributions? on ',cal))
    assert len(days)>=360 and (total or not any(int(d) for _,d in days))
    projects=[r for r in repos if r['name']!=owner and r['language'] and not r['fork']]
    langs=Counter()
    with ThreadPoolExecutor(4) as pool:
        for data in pool.map(languages,projects):
            langs.update(data)
    assert langs
    charts([(total,'Contribs',cyan),(sum(int(d)>0 for _,d in days),'Active days',lilac),(len(repos),'Repos',mint)],langs)
    heat(days)
    footer()
    return projects
