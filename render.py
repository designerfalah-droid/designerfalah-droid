import os, json, re, urllib.request
from pathlib import Path
from datetime import date, datetime, timedelta
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from art import *
os.chdir(Path(__file__).resolve().parent)
user='designerfalah-droid'
base='https://github.com/'+user
site=f'https://{user}.github.io/{user}/'
def fetch(url,cache,html=False):
    if os.getenv('LOCAL_DATA'):
        data=Path('../'+cache).read_text(encoding='utf8')
    else:
        req=urllib.request.Request(url,headers={'User-Agent':'Falah-profile'})
        with urllib.request.urlopen(req,timeout=35) as response:
            data=response.read().decode()
    return data if html else json.loads(data)

def history(repos):
    rs={r['name']:r for r in repos}
    names=['Tugas-portofolio','CodingCamp-27July26-Rafa-Falah-Labib']
    def read(name):
        r=rs[name]
        return fetch(r['url']+'/commits?per_page=10','commits-'+name+'.json'),fetch(r['url']+'/languages','languages-'+name+'.json')
    with ThreadPoolExecutor(2) as pool:
        (portfolio,lp),(life,ll)=list(pool.map(read,names))
    events=[(portfolio[0],'Portfolio website','latest'),(life[0],'Life Dashboard','main')]
    for name in names:
        events.append(({'sha':'','commit':{'author':{'date':rs[name]['created_at']}}},'Created '+('portfolio repo' if name==names[0] else 'Coding Camp repo'),'init'))
    events.sort(key=lambda row:row[0]['commit']['author']['date'],reverse=True)
    b=header(22,33,'git log --graph')+box(32,62,2,116,'#214b86')
    for i,(event,message,kind) in enumerate(events):
        y=71+i*37
        stamp=event['commit']['author']['date']
        when=datetime.fromisoformat(stamp[:10]).strftime('%d %b %Y')
        sha=event['sha'][:7]
        t=box(26,y-12,14,14,cyan if i==0 else blue,3)
        t+=txt(56,y,sha if sha else '   └─',17,sky if sha else dim,600)
        if i==0:
            t+=txt(146,y,'(HEAD → main)',17,cyan,700)+txt(306,y,message,17)
        else:
            t+=txt(146,y,'init:' if kind=='init' else 'push:',17,sky,700)+txt(211,y,message,17)
        t+=txt(874,y,when,16,dim,500,'end')
        b+=fx('entry',t,6.4+i*.21)
    save('log',211,b)
    return Counter(lp)+Counter(ll)

def stack():
    b=header(22,34,'ls stack/')
    icons=[
    ('HTML5','<path fill="currentColor" d="M4 3h40l-4 39 -16 5 -16 -5z"/><path fill="#14223a" d="M12 11h25l-1 5H18l1 5h16l-2 15 -9 3 -10 -3 -1 -8h6l1 4 4 1 4 -1 1 -6H13z"/>'),
    ('CSS3','<path fill="currentColor" d="M4 3h40l-4 39 -16 5 -16 -5z"/><path fill="#14223a" d="M12 11h25l-2 25 -11 3 -10 -3 -1 -8h6l1 4 4 1 5 -1 1 -6H18v-5h12l1 -5H13z"/>'),
    ('JavaScript',box(3,3,42,42,'currentColor',3)+txt(41,38,'JS',23,'#0b1627',900,'end')),
    ('Python','<path fill="currentColor" d="M23 2q-11 0 -11 6v5h12v2H9q-7 0 -7 10t7 10h2v-6q0-7 7-7h12q5 0 5-6V8q0-6-12-6Z"/><path fill="#72baff" d="M25 46q11 0 11-6v-5H24v-2h15q7 0 7-10T39 13h-2v6q0 7-7 7H18q-5 0-5 6v8q0 6 12 6Z"/><circle cx="18" cy="8" r="2" fill="#102340"/><circle cx="30" cy="40" r="2" fill="#102340"/>'),
    ('Git','<path fill="currentColor" d="M22 3q2-2 4 0l19 19q2 2 0 4L26 45q-2 2-4 0L3 26q-2-2 0-4z"/>'+path('M14 11l19 19M23 21v13',shade,3)+''.join(f'<circle cx="{x}" cy="{y}" r="3.5" fill="#101e32"/>' for x,y in [(23,20),(23,34),(33,30)])),
    ('SVG',path('M6 38C14 38 18 10 42 10M6 38V11M42 10v27',fg,3)+box(2,34,8,8,sky)+box(38,6,8,8,sky)+box(3,8,6,6,fg)+box(39,34,6,6,fg)),
    ('Actions',path('M17 13h18q6 0 6 6v7M11 20v10q0 7 7 7h9',fg,3)+'<circle cx="11" cy="13" r="8" stroke="currentColor" fill="#112139" stroke-width="3"/><path d="M9 9l6 4 -6 4Z" fill="currentColor"/><circle cx="36" cy="35" r="10" stroke="#72baff" fill="#112139" stroke-width="3"/>'+path('M31 35l4 4 6 -8',fg,2.5))]
    for i,(name,mark) in enumerate(icons):
        tile=box(0,0,116,96,'#101c2e',7)+box(1,1,114,94,'#0e192b',7)
        tile+='<g color="#deefff">'+group(34,9,mark)+'</g>'+txt(58,81,name,15,fg,600,'middle')
        b+=group(20+i*124,50,fx('rise',tile,6.96+i*.11))
    save('stack',164,b)

def metrics(repos,langs,days,total):
    b=panel(0,0,443,245)+panel(455,0,445,245)
    b+=header(22,35,'git stats')+header(479,35,'cloc --languages')
    numbers=[(total,'Contribs'),(sum(int(d)>0 for _,d in days),'Active days'),(len(repos),'Repos'),(sum(r['stargazers_count'] for r in repos),'Stars')]
    for i,(count,title) in enumerate(numbers):
        cells=round(10*count/max(1,max(v for v,_ in numbers)))
        x=35+i*103
        bar=''
        for j in range(10):
            for k in range(5):
                c=['#134498','#1551b9','#1967e2','#217bfa','#348dff','#419fff','#4db4ff','#5ec5ff','#75dcff','#97f1ff'][j]
                px=x+13*k
                y=186-j*13
                b+=box(px,y,11,10,'#111e31',1.5)
                if j<cells:bar+=box(px,y,11,10,c,1.5)
        b+=fx('rise',bar,7.8+i*.16)+txt(x+31,60,count,19,fg,700,'middle')+txt(x+31,224,title,14,dim,600,'middle')
    n=0
    for idx,(lang,v) in enumerate(langs.most_common()):
        c=[blue,sky,'#95efff','#5372df','#cacfff'][idx%5]
        start=round(n)
        n+=100*v/sum(langs.values())
        for j in range(start,round(n)):
            b+=fx('entry',box(481+j%10*17,60+j//10*16,14,13,c,2),7.9+j*.009)
        y=97+44*idx
        b+=box(671,y-12,12,12,c,2)+txt(693,y,lang,16,fg,600)+txt(877,y,f'{100*v/sum(langs.values()):.0f}%',16,c,700,'end')
    save('stats',245,b,frame=False)

def calendar():
    html=fetch('https://github.com/users/'+user+'/contributions','calendar-live.html',True)
    days=sorted(re.findall(r'data-date="([0-9-]+)"[^>]*data-level="([0-4])"',html))
    total=sum(int(n.replace(',','')) for n in re.findall(r'>([0-9,]+) contributions? on ',html))
    assert len(days)>=360 and (total or not any(int(d) for _,d in days))
    b=header(22,33,'git log --since="1 year ago"')
    offset=(date.fromisoformat(days[0][0]).weekday()+1)%7
    last=-4
    run=best=0
    for j,(stamp,d) in enumerate(days):
        col,row=divmod(j+offset,7)
        x,y=22+col*13,76+row*14
        t=date.fromisoformat(stamp)
        if t.day<=7 and col>last+2 and col<52:
            b+=txt(x,63,t.strftime('%b'),13,dim)
            last=col
        run=run+1 if int(d) else 0
        best=max(best,run)
        b+=fx('entry',box(x,y,10.7,11,['#162338','#1f62df',blue,sky,cyan][int(d)],2),8.6+col*.021)
    b+=box(729,49,1,133,line)
    for i,(name,count) in enumerate([('Total',total),('Longest streak',str(best)+'d'),('Current streak',str(run)+'d')]):
        b+=txt(751,56+i*51,name,14,dim)+txt(751,80+i*51,count,21,sky,700)
    b+=txt(22,201,days[0][0]+'   —   '+days[-1][0],14,dim)
    b+=txt(528,202,'Less',13,dim)+txt(675,202,'More',13,dim)
    for i,c in enumerate(['#162338','#1f62df',blue,sky,cyan]):b+=box(574+i*18,190,13,13,c,2)
    save('calendar',222,b)
    return days,total

def project(name,title,desc,stack,language):
    top=box(22,23,13,13,blue,2)+txt(47,36,title,20,fg,700)
    top+=fx('blink',path('M397 37l15 -15m-13 0h13v13',sky,2.5))
    for i,line in enumerate(desc):top+=txt(22,68+22*i,line,16,'#c3d2e6')
    x=22
    for tag in stack:
        w=18+9*len(tag)
        top+=box(x,110,w,25,'#15243b',5)+txt(x+9,128,tag,14,'#bcdbff',600)
        x+=w+8
    top+=box(22,155,10,10,'#f4d658' if language=='JavaScript' else '#598fff',2)+txt(40,165,language,15,dim)
    save(name,184,fx('entry',top,9.6 if name=='portfolio' else 9.85),w=444)

def finish():
    save('projects',54,header(22,34,'ls projects/'))
    project('portfolio','Developer Portfolio',['My web projects, certificates','and education in one place.'],['HTML','CSS','Responsive'],'CSS')
    project('life','Life Dashboard',['A focus timer, to-do list and','shortcuts for everyday work.'],['JavaScript','HTML','CSS'],'JavaScript')
    for name,title,symbol in [('code','GitHub','</>'),('play','Interactive','▶'),('repos','Repositories','↗')]:
        save(name,56,fx('blink',txt(63,35,symbol,18,sky,700,'end'))+txt(81,35,title,17,fg,700),w=292)
    b=header(22,34,'git push origin main')
    for i in range(71):
        b+=box(24+i*12,53,9,21,'#11213a',2)+fx('load',box(24+i*12,53,9,21,[blue,'#429aff',sky][min(2,i//29)],2),i*.036)
    b+=fx('done',txt(23,103,'Everything up-to-date',16,'#bdcde2')+fx('cursor',box(239,101,9,3,sky)))
    save('footer',122,b,'.load{animation:fill 8s steps(1) infinite}@keyframes fill{0%,12%{opacity:.05}13%,99%{opacity:1}}.done{animation:ack 8s steps(1) infinite}@keyframes ack{0%,44%{opacity:0}45%,100%{opacity:1}}')
    blocks=[f'[![Rafa Falah · Open interactive profile](banner.svg)]({site})',
        '![Recent projects](log.svg)','![HTML, CSS, JavaScript, Python, Git, SVG and GitHub Actions](stack.svg)',
        '![Public activity and project languages](stats.svg)','![Contribution history](calendar.svg)','![Projects](projects.svg)']
    def link(url,image,alt,width):
        return f'<a href="{url}"><img src="{image}.svg" width="{width}%" alt="{alt}"></a>'
    blocks+=[link(base+'/Tugas-portofolio','portfolio','Developer Portfolio',49)+' '+link(base+'/CodingCamp-27July26-Rafa-Falah-Labib','life','Life Dashboard',49),
        ' '.join([link(base,'code','GitHub',32),link(site,'play','Interactive',32),link(base+'?tab=repositories','repos','Repositories',32)]),'![Git push animation](footer.svg)']
    Path('README.md').write_text('\n\n'.join(blocks)+'\n',encoding='utf8')
if __name__=='__main__':
    repos=fetch('https://api.github.com/users/'+user+'/repos?per_page=100','repos-live.json')
    hero()
    stack()
    langs=history(repos)
    days,total=calendar()
    metrics(repos,langs,days,total)
    finish()
