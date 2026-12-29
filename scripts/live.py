"""Draws the live graphics (snake and numbers) from real GitHub data.
In GitHub Actions: GITHUB_TOKEN=... python scripts/live.py <user> <out>. With --sample it draws a made-up year for design previews."""
from lib import *
import datetime as dt,random,urllib.request
def gql(q,v):
    r=urllib.request.Request('https://api.github.com/graphql',json.dumps({'query':q,'variables':v}).encode(),{'Authorization':'bearer '+os.environ['GITHUB_TOKEN'],'User-Agent':'profile-readme'})
    d=json.load(urllib.request.urlopen(r,timeout=30))
    if d.get('errors'): sys.exit(str(d['errors']))
    return d['data']['user']
def fetch(user):
    u=gql('query($u:String!){user(login:$u){createdAt repositories(first:100,ownerAffiliations:OWNER,privacy:PUBLIC,isFork:false,orderBy:{field:PUSHED_AT,direction:DESC}){totalCount nodes{stargazerCount languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}}}',{'u':user})
    now=dt.datetime.now(dt.timezone.utc); days={}; total=0
    Q='query($u:String!,$a:DateTime!,$b:DateTime!){user(login:$u){contributionsCollection(from:$a,to:$b){contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}'
    for y in range(int(u['createdAt'][:4]),now.year+1):
        c=gql(Q,{'u':user,'a':f'{y}-01-01T00:00:00Z','b':f'{y}-12-31T23:59:59Z'})['contributionsCollection']['contributionCalendar']; total+=c['totalContributions']
        for w in c['weeks']:
            for d in w['contributionDays']:
                if d['date'].startswith(str(y)): days[d['date']]=d['contributionCount']
    lang={}
    for n in u['repositories']['nodes']:
        for e in n['languages']['edges']: lang[e['node']['name']]=lang.get(e['node']['name'],0)+e['size']
    return dict(days=days,total=total,stars=sum(n['stargazerCount'] for n in u['repositories']['nodes']),repos=u['repositories']['totalCount'],lang=lang,today=now.date())
def sample():
    R=random.Random(11); today=dt.date(2026,12,29); days={}
    for i in range(400):
        d=today-dt.timedelta(i); busy=R.random()<(.55 if d.weekday() in(6,0,1,2,3) else .2); days[d.isoformat()]=R.choice([1,1,2,3,4,6,9]) if busy else 0
    return dict(days=days,total=1288,stars=24,repos=28,lang=dict(TypeScript=52,JavaScript=27,CSS=9,HTML=8,GraphQL=4),today=today,longest=9,cur=1)
def streaks(days,today):
    best=run=0
    for k in sorted(k for k in days if k<=today.isoformat()):
        run=run+1 if days[k] else 0; best=max(best,run)
    d=today if days.get(today.isoformat()) else today-dt.timedelta(1); cur=0
    while days.get(d.isoformat()): cur+=1; d-=dt.timedelta(1)
    return cur,best
LV={'light':['#BBD9EC','#84B2D1','#4686B0','#1F4F75'],'dark':['#24507A','#3E7DAE','#84B2D1','#D6ECFA']}
def snake(D,th,nar):
    c=T[th]; W=26 if nar else 53; S=21; px,py=(20,64) if nar else (36,64); w,h=(584,240) if nar else (1184,240)
    end=D['today']; sun=end-dt.timedelta((end.weekday()+1)%7); a=sun-dt.timedelta(7*(W-1)); mx=max([v for k,v in D['days'].items() if k>=a.isoformat()]+[1])
    G={}; seen=set(); lab=''
    for i in range(W):
        for j in range(7):
            d=a+dt.timedelta(i*7+j)
            if d>end: continue
            v=D['days'].get(d.isoformat(),0); G[i,j]=0 if not v else min(4,1+int(3.999*min(1,v/max(4,mx*.6))))
            if d.day==1 and i<W-1 and (i,)not in seen: seen.add((i,)); lab+=t(px+i*S,44,d.strftime('%b'),17 if not nar else 21,c['mut'])
    left={k for k,v in G.items() if v}; p=(-2,3); path=[p]; eat={}
    while left:
        q=min(left,key=lambda k:(abs(k[0]-p[0])+abs(k[1]-p[1])+k[0]*.6,k))
        while p!=q:
            p=(p[0]+(1 if q[0]>p[0] else -1),p[1]) if p[0]!=q[0] else (p[0],p[1]+(1 if q[1]>p[1] else -1))
            path.append(p)
            if p in left: left.discard(p); eat[p]=len(path)-1
    while p[0]<W+8: p=(p[0]+1,p[1]); path.append(p)
    N=len(path)-1; hold=.04; D_=N*.085/(1-hold); pc=lambda i:i/N*100*(1-hold)
    kf='@keyframes s{'
    for i,(x,y) in enumerate(path):
        if i in(0,N) or (path[i+1][0]-x,path[i+1][1]-y)!=(x-path[i-1][0],y-path[i-1][1]): kf+=f'{pc(i):.2f}%{{transform:translate({px+x*S}px,{py+y*S}px)}}'
    css=kf+f'100%{{transform:translate({px+path[-1][0]*S}px,{py+path[-1][1]*S}px)}}}}.s{{transform:translate(-90px,0);animation:s {D_:.1f}s linear infinite}}.e{{animation-duration:{D_:.1f}s;animation-iteration-count:infinite;animation-timing-function:step-end}}'
    b=''
    for (i,j),v in G.items():
        r=f'x="{px+i*S}" y="{py+j*S}" width="17" height="17" rx="4"'
        b+=f'<rect {r} fill="{c["none"]}"/>'
        if v: css+=f'@keyframes e{i}_{j}{{0%{{opacity:1}}{pc(eat[i,j]):.2f}%{{opacity:0}}98%{{opacity:1}}}}'; b+=f'<rect class="e" style="animation-name:e{i}_{j}" {r} fill="{LV[th][v-1]}"/>'
    sc=YEL if th=='dark' else COR
    for k in range(6,-1,-1):
        z=19-k*1.4; o=(17-z)/2
        b+=f'<g class="s" style="animation-delay:{k*.085:.3f}s"><rect x="{o:.1f}" y="{o:.1f}" width="{z:.1f}" height="{z:.1f}" rx="{5 if k else 6}" fill="{sc}"/>'+('<circle cx="5.5" cy="6" r="2.2" fill="#0B1A2A"/><circle cx="11.5" cy="6" r="2.2" fill="#0B1A2A"/>' if k==0 else '')+'</g>'
    return wrap(w,h,'Contribution snake',css,f'<defs><clipPath id="r"><rect width="{w}" height="{h}" rx="20"/></clipPath></defs><g clip-path="url(#r)"><rect width="{w}" height="{h}" fill="{c["bg"]}"/>{lab}{b}</g>','A snake eats the days of my GitHub contribution calendar')
def stats(D,th,nar):
    c=T[th]; cur,best=streaks(D['days'],D['today']); cur=D.get('cur',cur); best=D.get('longest',best); K='#0B1A2A'
    ms=[]; y,m=D['today'].year,D['today'].month
    for _ in range(12):
        ms.insert(0,(dt.date(y,m,1).strftime('%b'),sum(v for k,v in D['days'].items() if k.startswith(f'{y}-{m:02}')))); m-=1
        if not m: y,m=y-1,12
    L=sorted(D['lang'].items(),key=lambda k:-k[1]); tot=sum(v for _,v in L) or 1; top=[(k,v/tot) for k,v in L[:5]]; o=1-sum(v for _,v in top)
    if o>.005: top.append(('Other',o))
    st=lambda x,y,s,f:f'<path class="st f" transform="translate({x} {y}) scale({s})" d="M12 1l3.3 6.9 7.5 1-5.5 5.3 1.4 7.5L12 18l-6.7 3.7 1.4-7.5L1.2 8.9l7.5-1z" fill="{f}"/>'
    css='.b{transform-origin:50% 100%;animation:b 1s cubic-bezier(.16,1,.3,1) backwards}@keyframes b{from{transform:scaleY(0)}}.st{animation:tw 3s ease-in-out infinite}@keyframes tw{50%{opacity:.55}}.fl{transform-origin:50% 100%;animation:fl 1.4s ease-in-out infinite alternate}@keyframes fl{from{transform:scaleY(.86) skewX(-3deg)}to{transform:scaleY(1.06) skewX(3deg)}}'
    flame=lambda x,y,s:f'<g transform="translate({x} {y}) scale({s})"><g class="fl f"><path d="M12 0c2 5 9 8 9 15a9 9 0 0 1-18 0c0-4 2-6 4-8 0 3 1 4 2 4 2-3 1-7 3-11z" fill="{COR}"/><path d="M12 12c1 3 4 4 4 7a4 4 0 0 1-8 0c0-3 3-4 4-7z" fill="{YEL}"/></g></g>'
    def bars(x,y,w,h,fs):
        mx=max(v for _,v in ms) or 1; s=w/12; o=''
        for i,(n,v) in enumerate(ms):
            hh=max(3,v/mx*h); o+=f'<rect class="b f" style="animation-delay:{i*.05:.2f}s" x="{x+i*s+4:.1f}" y="{y+h-hh:.1f}" width="{s-8:.1f}" height="{hh:.1f}" rx="4" fill="{YEL if v==mx and th=="dark" else COR if v==mx else BLUE}"/>'+t(round(x+i*s+s/2,1),y+h+24,n if fs<20 else n[0],fs,c['mut'],500,'middle')
            if v==mx: o+=t(round(x+i*s+s/2,1),round(y+h-hh-10,1),v,fs+2,c['ink'],700,'middle')
        return o
    LC=[CYA,YEL,VIO,COR,GRN,'#8FA9BF']
    def langs(x,y,w,fs,per):
        o='';p=x
        for i,(n,v) in enumerate(top): o+=f'<rect x="{p:.1f}" y="{y}" width="{max(2,v*w-3):.1f}" height="16" rx="4" fill="{LC[i]}"/>'; p+=v*w
        for i,(n,v) in enumerate(top): X=x+(i%per)*w/per; Y=y+50+(i//per)*34; o+=f'<circle cx="{X+7:.1f}" cy="{Y-6}" r="7" fill="{LC[i]}"/>'+t(round(X+22,1),Y,f'{n} {v*100:.0f}%',fs,c['ink'])
        return o
    n4=[(D['stars'],'stars'),(D['repos'],'public repos'),(cur,'day streak now'),(best,'day best streak')]
    if not nar:
        w,h=1184,440
        b=t(44,118,f"{D['total']:,}",92,c['ink'],700,extra='letter-spacing="-4"')+t(46,154,'contributions so far',22,c['mut'])
        for i,(v,l) in enumerate(n4):
            x=46+(i%2)*200; y=224+(i//2)*76; b+=t(x+44,y,v,36,c['ink'],700)+t(x+44,y+25,l,17,c['mut']); b+=st(x,y-27,1.25,YEL if th=='dark' else '#E5A400') if i==0 else flame(x+1,y-30,1.25) if i==2 else f'<path d="M{x+2} {y-26}h26v30l-13-8-13 8z" fill="{VIO}"/>' if i==1 else f'<path d="M{x+2} {y-24}h26v10a13 13 0 0 1-26 0zM{x+12} {y-4}h6v8h-6z" fill="{CYA}"/>'
        b+=t(500,72,'Last 12 months',22,c['ink'],700)+bars(496,110,644,178,17)+langs(46,356,1092,18,6)
    else:
        w,h=584,900; b=t(32,108,f"{D['total']:,}",96,c['ink'],700,extra='letter-spacing="-4"')+t(34,148,'contributions so far',26,c['mut'])
        for i,(v,l) in enumerate(n4):
            x=34+(i%2)*270; y=226+(i//2)*96; b+=t(x+50,y,v,44,c['ink'],700)+t(x+50,y+30,l,22,c['mut']); b+=st(x,y-32,1.5,YEL if th=='dark' else '#E5A400') if i==0 else flame(x+1,y-35,1.5) if i==2 else f'<path d="M{x+2} {y-30}h30v35l-15-9-15 9z" fill="{VIO}"/>' if i==1 else f'<path d="M{x+2} {y-28}h30v12a15 15 0 0 1-30 0zM{x+13} {y-4}h8v9h-8z" fill="{CYA}"/>'
        b+=t(34,430,'Last 12 months',27,c['ink'],700)+bars(28,474,528,180,22)+langs(34,732,516,22,2)
    return wrap(w,h,'GitHub numbers',css,f'<rect width="{w}" height="{h}" rx="20" fill="{c["bg"]}"/>{b}',f"{D['total']} contributions, {D['stars']} stars, {D['repos']} public repos, {cur} day streak now, {best} day best streak. Languages: "+', '.join(f'{n} {v*100:.0f}%' for n,v in top))
if __name__=='__main__':
    smp='--sample' in sys.argv; A=[a for a in sys.argv[1:] if a!='--sample']; D=sample() if smp else fetch(A[0]); out=A[-1]; os.makedirs(out,exist_ok=True)
    for th in T:
        for nar in (0,1):
            for n,f in (('snake',snake),('stats',stats)):
                s=f(D,th,nar); p=f'{n}-{th}'+('-mobile' if nar else ''); open(f'{out}/{p}.svg','w').write(s); print(p,len(s)//1024,'KB')
