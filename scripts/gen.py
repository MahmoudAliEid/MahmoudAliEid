"""Builds the static brand graphics for the profile README. Run: pip install fonttools brotli && python scripts/gen.py"""
from lib import *
OUT=sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,'..','..','assets'); os.makedirs(OUT,exist_ok=True)
def save(n,s): open(f'{OUT}/{n}.svg','w').write(s); print(n,len(s)//1024,'KB')

# ---------- banner ----------
CODE="""async function issueInvoice(order){ const lines=order.items.map(price); const net=sum(lines); const vat=round(net*0.15); const xml=buildInvoice({order,net,vat}); const signed=sign(xml); await queue.publish('invoice',signed); await db.transaction(async t=>{ await t.post('receivable',net+vat); await t.post('revenue',-net); }); return signed.id; } export default function Shop({items}){ const [cart,add]=useCart(); return <Grid>{items.map(i=><Card key={i.id} {...i} onAdd={()=>add(i)}/>)}</Grid> } app.post('/tap',auth,async(req,res)=>{ const tag=await nfc.read(req.body); await attendance.checkIn(tag.userId); res.json({ok:true}) }); """
def code(x,y,w,h):
    n=int(w/5.4); s=CODE*60; o=''; i=0
    for k in range(int(h/9.5)): o+=f'<tspan x="{x}" y="{y+k*9.5:.1f}">{escape(s[i:i+n])}</tspan>'; i+=n+13
    return f'<text font-size="9" font-weight="700" fill="#E3F1FB" style="font-family:ui-monospace,Menlo,Consolas,monospace" xml:space="preserve">{o}</text>'
# one typed line per kind of work, each in the language that fits it: (role, [(text, color)...])
CW,CC,CY,CV,CO='#DCEBF7',CYA,YEL,VIO,COR
TERM=[('Web apps',[('$ ',GRN),('npm create ',CW),('web-app',CY)]),
      ('ERP systems',[('var ',CV),('erp = ',CW),('new ',CV),('ErpSystem',CC),('();',CW)]),
      ('Online shops',[('<',CO),('OnlineShop ',CC),('open',CY),(' />',CO)]),
      ('Landing pages',[('.landing-page ',CY),('{ ',CW),('speed',CC),(': ',CW),('fast',CO),(' }',CW)]),
      ('Attendance systems',[('await ',CV),('nfc.',CW),('tap',CC),('(employee)',CW)]),
      ('Point of sale',[('SELECT ',CO),('* ',CW),('FROM ',CO),('point_of_sale',CY),(';',CW)]),
      ('APIs',[('$ ',GRN),('curl ',CW),('-X POST ',CV),('/api/orders',CY)])]
WORDS=[r for r,_ in TERM]
def terminal(X,Y,W,H,fs,bar_h):
    BG='#07121F'; N=len(TERM); seg=100/N; cw=fs*.6; px=22; y1=bar_h+fs*1.42; y2=H-fs*.98; big=fs*1.22; css=''; b=''
    for i,(role,parts) in enumerate(TERM):
        n=sum(len(p) for p,_ in parts); a=i*seg; ty=a+seg*(.05+.016*n); ok=ty+seg*.08; e=a+seg*.97
        vis=f'0%,{a:.2f}%{{opacity:0}}' if i else ''
        css+=(f'@keyframes g{i}{{{vis}{a+.01:.2f}%,{e:.2f}%{{opacity:1}}{e+.01:.2f}%,100%{{opacity:0}}}}'
              f'@keyframes c{i}{{0%,{a+seg*.05:.2f}%{{transform:none;animation-timing-function:steps({n})}}{ty:.2f}%,100%{{transform:translateX({n*cw:.1f}px)}}}}'
              f'@keyframes o{i}{{0%,{ok:.2f}%{{opacity:0;transform:translateY(12px)}}{ok+.9:.2f}%,100%{{opacity:1;transform:none}}}}'
              f'.g{i}{{opacity:{0 if i else 1};animation:g{i} {N*3.2:.1f}s step-end infinite}}.c{i}{{transform:translateX({n*cw:.1f}px);animation:c{i} {N*3.2:.1f}s linear infinite}}.o{i}{{animation:o{i} {N*3.2:.1f}s ease-out infinite}}')
        sp=''.join(f'<tspan fill="{f}">{escape(p)}</tspan>' for p,f in parts)
        s=fs*.5; oy=y2-big*.34
        b+=(f'<g class="g{i}"><text class="mo" x="{px}" y="{y1:.1f}" font-size="{fs}" font-weight="500" xml:space="preserve">{sp}</text>'
            f'<g class="c{i}"><rect x="{px}" y="{y1-fs:.1f}" width="{W-px}" height="{fs*1.35:.1f}" fill="{BG}"/><rect class="cu" x="{px+2}" y="{y1-fs*.86:.1f}" width="{cw:.1f}" height="{fs*1.1:.1f}" fill="{YEL}"/></g>'
            f'<g class="o{i}"><path d="M{px+2} {oy:.1f}l{s*.45:.1f} {s*.5:.1f} {s*.8:.1f} {-s:.1f}" fill="none" stroke="{GRN}" stroke-width="{fs*.17:.1f}" stroke-linecap="round" stroke-linejoin="round"/><text class="mo" x="{px+fs*1.1:.1f}" y="{y2:.1f}" font-size="{big:.1f}" font-weight="700" fill="{YEL}">{role}</text></g></g>')
    css+='.mo{font-family:O,"JetBrains Mono",ui-monospace,Consolas,monospace}.cu{animation:cu 1s step-end infinite}@keyframes cu{50%{opacity:0}}'
    dots=''.join(f'<circle cx="{px+6+j*bar_h*.62:.1f}" cy="{bar_h/2}" r="{bar_h*.19:.1f}" fill="{f}"/>' for j,f in enumerate((COR,'#FFFFFF','#17395C')))
    return css,f'<g transform="translate({X} {Y})"><clipPath id="tw"><rect width="{W}" height="{H}" rx="14"/></clipPath><g clip-path="url(#tw)"><rect width="{W}" height="{H}" fill="{BG}"/><rect width="{W}" height="{bar_h}" fill="{YEL}"/>{dots}{b}</g><rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="12.5" fill="none" stroke="{YEL}" stroke-width="3"/></g>'
def hero(th,nar):
    c=dict(bg='#A9D0EA',m='#FFFFFF',tx='#0B1A2A',ring='#0B1A2A',pill='#0B1A2A',pt=YEL) if th=='light' else dict(bg='#0E2238',m=BLUE,tx='#FFFFFF',ring=YEL,pill=YEL,pt='#0B1A2A')
    if nar: w,h=720,1176; mx,my,ms=-62,558,.93; px,py,pw=60,616,600; path=[(545,856),(330,766),(200,1006),(450,1036)]; r=118
    else: w,h=1200,580; mx,my,ms=478,62,.86; px,py,pw=640,82,532; path=[(1035,350),(905,235),(760,410),(960,470)]; r=108
    ph=pw*1122/1200; pic=f'<image href="data:image/webp;base64,{b64("portrait.webp")}" x="{px}" y="{py}" width="{pw}" height="{ph:.0f}"/>'
    M=f'<g transform="translate({mx} {my}) scale({ms})" fill="{c["m"]}">'+''.join(f'<g class="m" style="animation-delay:{i*.12:.2f}s"><path d="{logo[p]}"/></g>' for i,p in enumerate(MP))+'</g>'
    grid='<path d="'+''.join(f'M{x} 0V{h}' for x in range(48,w,48))+''.join(f'M0 {y}H{w}' for y in range(48,h,48))+'" stroke="#2F6690" opacity=".45"/>'
    outl=f'<g fill="none" stroke="{YEL}" stroke-width="3.5" stroke-dasharray="9 8" transform="translate({mx} {my}) scale({ms})">'+''.join(f'<path d="{logo[p]}"/>' for p in MP)+'</g>'
    inner=f'<rect width="{w}" height="{h}" fill="#0B1929"/>{grid}{outl}<g mask="url(#k)"><rect x="{px}" y="{py}" width="{pw}" height="{ph:.0f}" fill="#2F6690"/>{code(px,py,pw,ph)}</g>'
    pts=path+[path[0]]; st=[0,22,48,72]
    kf=lambda n,s:'@keyframes '+n+'{'+''.join(f'{max(0,p-(6 if i else 0))}%,{p+6}%{{transform:translate({s*x}px,{s*y}px)}}' for i,(p,(x,y)) in enumerate(zip(st,pts)))+f'94%,100%{{transform:translate({s*pts[-1][0]}px,{s*pts[-1][1]}px)}}}}'
    x0,y0=path[0]; e='16s cubic-bezier(.65,0,.35,1) 1.2s infinite'
    tcss,term=terminal(44,416,632,178,32,38) if nar else terminal(56,398,540,146,25,30)
    css=(f'.m{{animation:drop .9s cubic-bezier(.16,1,.3,1) backwards}}@keyframes drop{{from{{transform:translateY(-700px)}}}}'+kf('l',1)+kf('n',-1)+tcss
      +f'.l{{transform:translate({x0}px,{y0}px);animation:l {e}}}.n{{transform:translate({-x0}px,{-y0}px);animation:n {e}}}')
    lens=f'<g class="l"><g clip-path="url(#c)"><g class="n">{inner}</g></g><circle r="{r}" fill="none" stroke="{c["ring"]}" stroke-width="6"/></g>'
    lg=f'<g transform="translate({40 if nar else 56} {34 if nar else 28}) scale({.17 if nar else .125})" fill="{c["tx"]}">'+''.join(f'<path d="{d}"/>' for d in logo.values())+'</g>'
    ls='letter-spacing="-2.6"'
    if nar: X,Y=44,190; L=('Mahmoud Ali builds','the systems','companies run on.'); fs=70
    else: X,Y=56,178; L=('Mahmoud Ali','builds the systems','companies run on.'); fs=68
    fs=fit(L,640 if nar else 560,76 if nar else 72); tx=''.join(big(X,Y+i*72,s,fs,c['tx']) for i,s in enumerate(L)); y=Y+2*72+(58 if nar else 56)
    fz=32 if nar else 28; tx+=acc(X+2,y,'Full-stack software engineer for',fz+5,YEL if th=='dark' else c['tx'])
    tx+=term
    d=f'<defs><clipPath id="r"><rect width="{w}" height="{h}" rx="20"/></clipPath><clipPath id="c"><circle r="{r}"/></clipPath><mask id="k">{pic}</mask></defs>'
    return wrap(w,h,'Mahmoud Ali builds the systems companies run on',css,d+f'<g clip-path="url(#r)"><rect width="{w}" height="{h}" fill="{c["bg"]}"/>{M}{pic}{lens}{lg}{tx}</g>','Full-stack software engineer for '+', '.join(WORDS))

# ---------- what I build: six small working scenes ----------
W_='#FFFFFF'; K='#0B1A2A'
def bar(x,y,w,h=8,f=K,o=1): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{f}" opacity="{o}"/>'
def s_erp():
    rows=''.join(f'<rect class="er" style="animation-delay:{i*1.5}s" x="28" y="{30+i*40}" width="312" height="34" rx="6" fill="{YEL}" opacity="0"/>{bar(42,43+i*40,[92,120,74,106][i],8,W_)}{bar(196,43+i*40,46,8,W_,.5)}<rect x="272" y="{38+i*40}" width="54" height="18" rx="9" fill="{[GRN,GRN,COR,GRN][i]}"/>' for i in range(4))
    bars=''.join(f'<rect class="eb f" style="animation-delay:{-i*.7}s" x="{374+i*24}" y="{188-hh}" width="16" height="{hh}" rx="3" fill="{BLUE}"/>' for i,hh in enumerate((58,92,76,124)))
    import random; R=random.Random(4); q=''.join(f'<rect x="{484+a*9}" y="{98+b*9}" width="9" height="9"/>' for a in range(8) for b in range(8) if R.random()<.5 and not((a<3 or a>4)and b<3) and not(a<3 and b>4))
    eye=''.join(f'<path d="M{x} {y}h27v27h-27zM{x+6} {y+6}v15h15v-15z" fill-rule="evenodd"/>' for x,y in((484,98),(529,98),(484,143)))
    return f'<rect width="584" height="260" fill="#17395C"/>{rows}{bars}<rect x="474" y="88" width="92" height="92" rx="8" fill="{W_}"/><g fill="{K}">{q}{eye}</g><rect class="qs" x="474" y="88" width="92" height="5" fill="{COR}"/>','ERP and e-invoicing',W_
def s_nfc():
    waves=''.join(f'<path class="nw" style="animation-delay:{i*.16}s" d="M{170-i*15} {82-i*14}q-{16+i*7} {28+i*14} 0 {56+i*28}" fill="none" stroke="{K}" stroke-width="7" stroke-linecap="round"/>' for i in range(3))
    return f'<rect width="284" height="260" fill="{YEL}"/><rect x="190" y="38" width="70" height="146" rx="14" fill="{K}"/><rect x="202" y="52" width="46" height="60" rx="5" fill="#2F6690"/><path class="nk" d="M213 82l8 9 16-18" fill="none" stroke="{GRN}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><circle cx="225" cy="150" r="13" fill="none" stroke="{BLUE}" stroke-width="5"/>{waves}<g class="nc"><rect x="26" y="70" width="104" height="70" rx="10" fill="{W_}"/><circle cx="50" cy="98" r="12" fill="{BLUE}"/>{bar(72,90,44)}{bar(72,106,30,8,K,.4)}{bar(38,122,80,7,K,.4)}</g>','NFC attendance',K
def s_pos():
    rc=''.join(bar(108,34+i*18,[50,38,56,44][i],7,K,.75)+bar(172,34+i*18,16,7,K,.4) for i in range(4))+bar(108,112,80,10)
    return f'<rect width="284" height="260" fill="{VIO}"/><g clip-path="url(#pc)"><g class="pr"><path d="M94 14h108v140h-108z" fill="{W_}"/>{rc}</g></g><path d="M58 112h180a12 12 0 0 1 12 12v58a12 12 0 0 1-12 12H58a12 12 0 0 1-12-12v-58a12 12 0 0 1 12-12z" fill="{K}"/><rect x="82" y="122" width="132" height="6" rx="3" fill="{VIO}"/>'+''.join(f'<rect class="pk" style="animation-delay:{i*.35}s" x="{64+(i%5)*33}" y="{140+(i//5)*22}" width="25" height="15" rx="4" fill="{[W_,W_,W_,W_,GRN,W_,W_,W_,W_,YEL][i]}"/>' for i in range(10)),'Point of sale',K
def s_con():
    return f'<rect width="284" height="260" fill="{CYA}"/><path d="M58 24h118l32 32v138H58z" fill="{W_}"/><path d="M176 24v32h32z" fill="{BLUE}"/>'+''.join(bar(78,60+i*17,[70,108,96,108][i],7,K,.55) for i in range(4))+f'<path d="M78 172h72" stroke="{K}" stroke-width="3" opacity=".4"/><path class="cs" d="M80 164c10-26 20-26 18-6s10 4 16-8 10 0 10 6 10 2 22-6" pathLength="100" fill="none" stroke="{DEEP}" stroke-width="5" stroke-linecap="round"/><g class="cp f"><circle cx="204" cy="158" r="34" fill="{COR}"/><path d="M188 159l12 12 21-25" fill="none" stroke="{K}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></g>','Contracts',K
def s_shop():
    it=''.join(f'<g class="si" style="animation-delay:{i*2}s">{x}</g>' for i,x in enumerate((f'<path d="M122 30l18-8 18 8 14 14-12 12-6-5v35h-28v-35l-6 5-12-12z" fill="{W_}"/>',f'<rect x="122" y="28" width="36" height="56" rx="7" fill="{K}"/><rect x="127" y="35" width="26" height="38" fill="{CYA}"/>',f'<path d="M112 74v-16l22-6 10-20 14 4v20l12 6v12z" fill="{YEL}"/>')))
    return f'<rect width="284" height="260" fill="{COR}"/><path d="M108 104v-18a32 32 0 0 1 64 0v18" fill="none" stroke="{K}" stroke-width="8"/>{it}<path d="M72 100h136l12 94H60z" fill="{K}"/><path d="M108 116v8a32 32 0 0 0 64 0v-8" fill="none" stroke="{COR}" stroke-width="7" stroke-linecap="round"/><circle class="sb f" cx="212" cy="98" r="21" fill="{YEL}"/>','Online shops',K
def s_land():
    pg=f'<rect x="150" y="54" width="400" height="150" fill="{W_}"/>{bar(172,76,150,14)}{bar(172,98,112,14)}{bar(172,124,130,7,K,.45)}<rect class="lb f" x="172" y="146" width="82" height="28" rx="8" fill="{COR}"/><circle cx="454" cy="126" r="56" fill="{YEL}"/><path d="M398 182l38-52 26 30 18-20 30 42z" fill="{DEEP}"/><rect x="150" y="204" width="400" height="140" fill="#DCEBF5"/>'+''.join(f'<rect x="{172+i*124}" y="224" width="108" height="72" rx="6" fill="{[VIO,CYA,YEL][i]}"/>{bar(172+i*124,308,80,8)}' for i in range(3))
    return f'<rect width="584" height="260" fill="{BLUE}"/><rect x="150" y="26" width="400" height="172" rx="10" fill="{K}"/>'+''.join(f'<circle cx="{168+i*16}" cy="40" r="5" fill="{f}"/>' for i,f in enumerate((COR,YEL,GRN)))+f'<g clip-path="url(#lc)"><g class="lp">{pg}</g></g><rect x="34" y="44" width="84" height="148" rx="12" fill="{K}"/><g clip-path="url(#lm)"><g class="lq"><rect x="40" y="54" width="72" height="250" fill="{W_}"/>{bar(48,66,50,9)}{bar(48,80,38,9)}<circle cx="76" cy="122" r="24" fill="{YEL}"/><rect x="48" y="156" width="56" height="16" rx="5" fill="{COR}"/><rect x="48" y="184" width="56" height="34" rx="4" fill="{VIO}"/><rect x="48" y="226" width="56" height="34" rx="4" fill="{CYA}"/></g></g><path class="lu" d="M0 0l0 26 7-6 5 12 6-3-5-11 9-1z" fill="{K}" stroke="{W_}" stroke-width="2"/>','Landing pages',K
def build(nar):
    S=[(s_erp,584),(s_nfc,284),(s_pos,284),(s_con,284),(s_shop,284),(s_land,584)]
    pos=[(0,0),(600,0),(900,0),(0,276),(300,276),(600,276)] if not nar else [(0,0),(0,276),(300,276),(0,552),(300,552),(0,828)]
    w,h=(1184,536) if not nar else (584,1088); b=''
    for i,((f,tw),(x,y)) in enumerate(zip(S,pos)):
        art,title,tc=f(); b+=f'<g transform="translate({x} {y})" clip-path="url(#b{tw})">{art}{big(24,236,title,26,tc)}</g>'
    css='''.er{animation:er 6s infinite}@keyframes er{0%,22%{opacity:.28}25%,100%{opacity:0}}
.eb{transform-origin:50% 100%;animation:eb 4s ease-in-out infinite alternate}@keyframes eb{from{transform:scaleY(.45)}to{transform:scaleY(1)}}
.qs{animation:qs 3s ease-in-out infinite alternate}@keyframes qs{to{transform:translateY(87px)}}
.nc{animation:nc 5s cubic-bezier(.65,0,.35,1) infinite}@keyframes nc{0%,12%,88%,100%{transform:none}34%,62%{transform:translate(12px,-4px) rotate(-4deg)}}
.nw{opacity:.18;animation:nw 5s infinite}@keyframes nw{0%,30%,64%,100%{opacity:.18}38%,54%{opacity:1}}
.nk{animation:nk 5s infinite}@keyframes nk{0%,40%{opacity:0}44%,84%{opacity:1}90%,100%{opacity:0}}
.pr{animation:pr 6s steps(9) infinite}@keyframes pr{0%{transform:translateY(100px)}60%,86%{transform:none}100%{transform:translateY(-160px)}}
.pk{animation:pk 3.5s infinite}@keyframes pk{0%,8%{opacity:.35}12%,100%{opacity:1}}
.cs{stroke-dasharray:100;animation:cs 6s ease-in-out infinite}@keyframes cs{0%,8%{stroke-dashoffset:100}38%,92%{stroke-dashoffset:0}100%{stroke-dashoffset:100}}
.cp{transform-origin:50% 50%;animation:cp 6s cubic-bezier(.34,1.56,.64,1) infinite}@keyframes cp{0%,42%{transform:scale(1.7) rotate(-30deg);opacity:0}50%,92%{transform:rotate(-10deg);opacity:1}100%{opacity:0;transform:rotate(-10deg)}}
.si{opacity:0;animation:si 6s cubic-bezier(.55,0,.8,.4) infinite}@keyframes si{0%{transform:translateY(-90px);opacity:1}14%{transform:none;opacity:1}28%{transform:translateY(90px);opacity:1}29%,100%{transform:translateY(90px);opacity:0}}
.sb{transform-origin:50% 50%;animation:sb 2s infinite}@keyframes sb{0%,24%,50%,100%{transform:none}34%{transform:scale(1.35)}}
.lp{animation:lp 9s cubic-bezier(.65,0,.35,1) infinite}@keyframes lp{0%,38%{transform:none}52%,82%{transform:translateY(-140px)}96%,100%{transform:none}}
.lq{animation:lq 9s cubic-bezier(.65,0,.35,1) infinite}@keyframes lq{0%,38%{transform:none}52%,82%{transform:translateY(-84px)}96%,100%{transform:none}}
.lb{transform-origin:50% 50%;animation:lb 9s infinite}@keyframes lb{0%,25%,31%,100%{transform:none}28%{transform:scale(.9)}}
.lu{transform:translate(232px,162px);animation:lu 9s cubic-bezier(.65,0,.35,1) infinite}@keyframes lu{0%{transform:translate(400px,190px)}22%,38%{transform:translate(232px,162px)}60%,80%{transform:translate(360px,120px)}100%{transform:translate(400px,190px)}}'''
    d='<defs><clipPath id="b584"><rect width="584" height="260" rx="20"/></clipPath><clipPath id="b284"><rect width="284" height="260" rx="20"/></clipPath><clipPath id="pc"><rect x="80" y="0" width="140" height="124"/></clipPath><clipPath id="lc"><rect x="150" y="54" width="400" height="144"/></clipPath><clipPath id="lm"><rect x="40" y="54" width="72" height="128" rx="4"/></clipPath></defs>'
    return wrap(w,h,'What I build',css,d+b,'ERP and e-invoicing, NFC attendance, point of sale, contract approvals, online shops, landing pages')

# ---------- learning now: four AI scenes ----------
def l_int():
    return f'<rect width="284" height="260" fill="{BLUE}"/><rect x="26" y="34" width="232" height="152" rx="12" fill="{K}"/><rect x="38" y="46" width="58" height="128" rx="7" fill="#17395C"/>'+''.join(bar(48,60+i*20,36,7,BLUE,.7) for i in range(4))+f'<rect class="a1" x="134" y="50" width="112" height="34" rx="12" fill="{W_}"/><g class="a1">{bar(148,63,78,8,K,.6)}</g><g class="a2"><rect x="108" y="96" width="120" height="72" rx="12" fill="{YEL}"/>{bar(122,112,88,8)}{bar(122,130,70,8)}{bar(122,148,46,8)}</g>','AI integration',K
def l_rag():
    dc=''.join(f'<g transform="translate({34+i*56} 36)"><g class="{"rd" if i==2 else "rn"}"><rect width="48" height="62" rx="6" fill="{W_}"/>{bar(9,13,30,6,K,.6)}{bar(9,26,22,6,K,.6)}{bar(9,39,28,6,K,.6)}</g></g>' for i in range(4))
    return f'<rect width="284" height="260" fill="{VIO}"/>{dc}<rect class="rs" x="32" y="30" width="52" height="74" rx="8" fill="none" stroke="{YEL}" stroke-width="7"/><rect x="34" y="130" width="216" height="56" rx="12" fill="{K}"/><g class="ra">{bar(52,146,150,8,YEL)}{bar(52,164,104,8,W_)}</g>','RAG systems',K
def l_age():
    P=[(142,42),(228,108),(142,176),(56,108)]
    return f'<rect width="284" height="260" fill="{COR}"/><ellipse cx="142" cy="109" rx="86" ry="67" fill="none" stroke="{K}" stroke-width="5" stroke-dasharray="4 12" stroke-linecap="round"/>'+''.join(f'<circle class="gn f" style="animation-delay:{i*1.5}s" cx="{x}" cy="{y}" r="19" fill="{f}"/>' for i,((x,y),f) in enumerate(zip(P,(W_,YEL,CYA,W_))))+f'<g><path d="M142 68v14" stroke="{K}" stroke-width="5"/><rect x="106" y="80" width="72" height="54" rx="15" fill="{K}"/><g class="ey f"><circle cx="128" cy="106" r="7" fill="{YEL}"/><circle cx="156" cy="106" r="7" fill="{YEL}"/></g></g>','AI agents',K
def l_wf():
    nd=lambda x,y,f,i:f'<g class="wn f" style="animation-delay:{i*.9}s"><rect x="{x}" y="{y}" width="60" height="46" rx="12" fill="{f}"/>{bar(x+13,y+19,34)}</g>'
    pa='M86 109H112V63H150M112 109V155H150M210 63h20v46h0M210 155h20v-46'
    return f'<rect width="284" height="260" fill="{CYA}"/><path d="{pa}" fill="none" stroke="{K}" stroke-width="5" stroke-linejoin="round"/><path class="wp" d="M56 109H112V63H180H230V109" pathLength="100" fill="none" stroke="{W_}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path class="wp" d="M56 109H112V155H180H230V109" pathLength="100" fill="none" stroke="{W_}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>{nd(26,86,YEL,0)}{nd(150,40,W_,1)}{nd(150,132,W_,1)}<circle class="wn f" style="animation-delay:1.8s" cx="230" cy="109" r="26" fill="{K}"/><path d="M219 110l8 8 15-17" fill="none" stroke="{GRN}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>','Automation',K
def learn(nar):
    S=[l_int,l_rag,l_age,l_wf]; w,h=(1184,260) if not nar else (584,536); b=''
    for i,f in enumerate(S):
        x,y=(i*300,0) if not nar else ((i%2)*300,(i//2)*276); art,title,tc=f()
        b+=f'<g transform="translate({x} {y})" clip-path="url(#q)">{art}{big(24,236,title,26,tc)}</g>'
    css='''.a1{animation:a1 6s infinite}@keyframes a1{0%,4%{opacity:0}8%,92%{opacity:1}98%,100%{opacity:0}}
.a2{animation:a2 6s cubic-bezier(.16,1,.3,1) infinite}@keyframes a2{0%,30%{opacity:0;transform:translateY(24px)}42%,92%{opacity:1;transform:none}98%,100%{opacity:0}}
.rs{transform:translateX(112px);animation:rs 6s cubic-bezier(.65,0,.35,1) infinite}@keyframes rs{0%,6%{transform:none}18%,22%{transform:translateX(168px)}36%,90%{transform:translateX(112px)}100%{transform:none}}
.rn{animation:rn 6s infinite}@keyframes rn{0%,36%{opacity:1}44%,88%{opacity:.45}96%,100%{opacity:1}}
.ra{animation:ra 6s steps(12) infinite;clip-path:inset(0)}@keyframes ra{0%,44%{clip-path:inset(0 100% 0 0)}72%,92%{clip-path:inset(0)}93%,100%{clip-path:inset(0 100% 0 0)}}
.gn{transform-origin:50% 50%;animation:gn 6s infinite}@keyframes gn{0%,22%,100%{transform:none}10%{transform:scale(1.4)}}
.ey{transform-origin:50% 50%;animation:ey 4s infinite}@keyframes ey{0%,92%,100%{transform:none}96%{transform:scaleY(.1)}}
.wp{stroke-dasharray:14 200;stroke-dashoffset:14;animation:wp 3.6s linear infinite}@keyframes wp{to{stroke-dashoffset:-100}}
.wn{transform-origin:50% 50%;animation:wn 3.6s infinite}@keyframes wn{0%,26%,100%{transform:none}13%{transform:scale(1.12)}}'''
    return wrap(w,h,'Learning now',css,'<defs><clipPath id="q"><rect width="284" height="260" rx="20"/></clipPath></defs>'+b,'AI integration, RAG systems, AI agents, workflows and automation')

# ---------- experience: four steps ----------
J=[('IZO MENA','Frontend developer','Aug 2023 to Apr 2024',('Moved an old PHP ERP','to Next.js and React'),BLUE),
   ('Raya IT','Frontend developer','May 2024 to Feb 2025',('Reusable interfaces in','React, Next.js and Vue'),CYA),
   ('Future of Egypt','Frontend, then full-stack','Mar 2025 to May 2026',('Government contract','system, .NET and React'),VIO),
   ('Alpha OMQ','Full-stack developer','May 2026 to Dec 2026',('An ERP from scratch,','in a team of 3 developers'),YEL)]
def exp(nar):
    tok=lambda:f'<g class="tk"><g class="tb"><rect x="-32" y="-64" width="64" height="64" rx="15" fill="{COR}"/>{mark(-39.5,-49.5,.0745,K)}</g></g>'
    b=''
    if not nar:
        w,h=1184,372; P=[]
        for i,(co,ro,da,li,f) in enumerate(J):
            x=i*296; y=178-i*38; b+=f'<path d="M{x} {h}V{y}h296V{h}z" fill="{f}"/>'+big(x+22,y+44,co,28,K)+t(x+22,y+74,ro,20,K,700)+t(x+22,y+102,da,19,K)+t(x+22,y+146,li[0],20,K)+t(x+22,y+172,li[1],20,K); P.append((x+240,y))
    else:
        w,h=584,840; P=[]
        for i,(co,ro,da,li,f) in enumerate(J):
            y=70+i*192; ww=[416,472,528,584][i]; b+=f'<rect y="{y}" width="{ww}" height="192" fill="{f}"/>'+big(24,y+44,co,31,K)+t(24,y+76,ro,23,K,700)+t(24,y+106,da,22,K)+t(24,y+146,li[0],22,K)+t(24,y+174,li[1],22,K); P.append((ww-46,y))
        P=[(P[0][0],70)]+[(p[0],p[1]) for p in P[1:]]
    kf='@keyframes tk{'; 
    for i,(x,y) in enumerate(P):
        a=i*22; kf+=f'{a}%,{a+14}%{{transform:translate({x}px,{y}px)}}'
        if i<3:
            nx,ny=P[i+1]; kf+=f'{a+18}%{{transform:translate({(x+nx)/2}px,{min(y,ny)-(26 if not nar else 40)}px)}}'
    kf+=f'94%{{transform:translate({P[3][0]}px,{P[3][1]}px);opacity:1}}97%{{transform:translate({P[3][0]}px,{P[3][1]}px);opacity:0}}97.1%{{transform:translate({P[0][0]}px,{P[0][1]}px);opacity:0}}100%{{transform:translate({P[0][0]}px,{P[0][1]}px);opacity:1}}}}'
    css=kf+f'.tk{{transform:translate({P[3][0]}px,{P[3][1]}px);animation:tk 11s cubic-bezier(.45,0,.55,1) infinite}}'
    return wrap(w,h,'Experience',css,f'<defs><clipPath id="r"><path d="M0 0H{w}V{h-20}a20 20 0 0 1-20 20H20a20 20 0 0 1-20-20z"/></clipPath></defs><g clip-path="url(#r)">{b}</g>{tok()}','; '.join(f'{a}, {r}, {d}: {" ".join(l)}' for a,r,d,l,_ in J))

# ---------- tools: a keyboard ----------
FE=[('React-Dark','React'),('NextJS-Dark','Next.js'),('Angular-Dark','Angular'),('VueJS-Dark','Vue'),('TypeScript','TypeScript'),('JavaScript','JavaScript'),('Redux','Redux'),('TailwindCSS-Dark','Tailwind'),('MaterialUI-Dark','MUI'),('Vite-Dark','Vite'),('HTML','HTML'),('CSS','CSS'),('Sass','Sass'),('Bootstrap','Bootstrap'),('Zustand','Zustand')]
BE=[('NodeJS-Dark','Node.js'),('NestJS-Dark','NestJS'),('ExpressJS-Dark','Express'),('DotNet','.NET'),('CS','C#'),('GraphQL-Dark','GraphQL'),('RabbitMQ-Dark','RabbitMQ')]
DA=[('PostgreSQL-Dark','Postgres'),('MongoDB','MongoDB'),('Redis-Dark','Redis'),('MySQL-Dark','MySQL'),('Prisma','Prisma')]
DO=[('Docker','Docker'),('GithubActions-Dark','Actions'),('Git','Git'),('Github-Dark','GitHub'),('Vercel-Dark','Vercel'),('Sentry','Sentry')]
TE=[('Jest','Jest'),('Playwright','Playwright'),('Postman','Postman')]
GR=[('Front end',CYA,FE),('Back end',VIO,BE),('Data',YEL,DA),('DevOps',COR,DO),('Testing',GRN,TE)]
def keys(th,nar):
    c=T[th]; U=96; H=112; pad=20
    seq=[]
    if not nar:
        cols=12
        rows=[[('L',0,2)]+[('K',0,k) for k in FE[:10]],[('K',0,k) for k in FE[10:]]+[('L',2,2)]+[('K',2,k) for k in DA],[('L',1,2)]+[('K',1,k) for k in BE]+[('E',0,3)],[('L',3,2)]+[('K',3,k) for k in DO]+[('L',4,1)]+[('K',4,k) for k in TE]]
    else:
        cols=5; rows=[]
        for g,(n,col,ks) in enumerate(GR):
            L=5-len(ks)%5 if len(ks)%5 else 5; cur=[('L',g,L)]; used=L
            for k in ks:
                if used==5: rows.append(cur);cur=[];used=0
                cur.append(('K',g,k)); used+=1
            rows.append(cur)
        rows.append([('E',0,5)])
    w=cols*U+2*pad; h=len(rows)*H+2*pad; b=''; n=0; tot=sum(len(r) for r in rows); D=12
    side='#8FA9BF' if th=='light' else '#2C4866'
    for ri,row in enumerate(rows):
        x=pad; y=pad+ri*H
        for typ,g,v in row:
            u=v if typ!='K' else 1; kw=u*U-10; dl=n/tot*D*.86; n+=1
            if typ=='K':
                face=icon(v[0],x+10,y+4,U-20-10+4); base=f'<rect x="{x}" y="{y+6}" width="{kw}" height="{H-12}" rx="14" fill="{side}"/><rect x="{x}" y="{y+6}" width="{kw}" height="{H-12}" rx="14" fill="{GR[g][1]}" class="g" style="animation-delay:{dl:.2f}s"/>'
                lab=t(x+kw/2,y+96,v[1],15,'#0B1A2A' if th=='light' else '#FFFFFF',700,'middle',f'class="gt" style="animation-delay:{dl:.2f}s"')
                b+=base+f'<g class="k" style="animation-delay:{dl:.2f}s"><rect x="{x+4}" y="{y}" width="{kw-8}" height="78" rx="13" fill="{"#F7FAFD" if th=="light" else "#16304B"}"/>{face}</g>'+lab
            elif typ=='L':
                nme,col,_=GR[g]; b+=f'<rect x="{x}" y="{y+6}" width="{kw}" height="{H-12}" rx="14" fill="{col}" opacity=".55"/><g class="k" style="animation-delay:{dl:.2f}s"><rect x="{x}" y="{y}" width="{kw}" height="{H-20}" rx="14" fill="{col}"/>'+(big(x+18,y+54,nme,26,K) if u>1 else big(x+kw/2,y+52,nme,17,K,'text-anchor="middle"'))+'</g>'
            else:
                b+=f'<rect x="{x}" y="{y+6}" width="{kw}" height="{H-12}" rx="14" fill="{DEEP}"/><g class="k" style="animation-delay:{dl:.2f}s"><rect x="{x}" y="{y}" width="{kw}" height="{H-20}" rx="14" fill="{BLUE}"/>{mark(x+kw/2-.5*.17*1055,y+9,.17,K,list(logo))}</g>'
            x+=u*U
    css=f'.k{{animation:k {D}s infinite}}@keyframes k{{0%,2.4%,100%{{transform:none}}1%{{transform:translateY(7px)}}}}.g{{opacity:0;animation:g {D}s infinite}}@keyframes g{{0%{{opacity:0}}1%{{opacity:1}}9%,100%{{opacity:0}}}}'
    return wrap(w,h,'Technologies I use',css,f'<rect width="{w}" height="{h}" rx="24" fill="{c["plate"]}"/>{b}','; '.join(f'{n}: '+', '.join(k[1] for k in ks) for n,_,ks in GR))

# ---------- creator strip ----------
R_=[2,3,4,6,1,7,9,12]
FR=['#17395C',COR,VIO,'#FFFFFF',DEEP,CYA,K,GRN]   # one frame color per video
def creator(nar):
    w,h=(1184,380) if not nar else (584,640); cw,ch=172,229; pd=9; chin=34; fw,fh=cw+2*pd,ch+pd+chin; g=20; span=len(R_)*(fw+g); im=''
    for i,r in enumerate(R_):
        x=i*(fw+g); f=FR[i]; on=K if f in(COR,VIO,'#FFFFFF',CYA,GRN) else '#FFFFFF'; y=pd+ch+chin/2
        im+=(f'<rect x="{x}" width="{fw}" height="{fh}" rx="20" fill="{f}"/><image href="data:image/webp;base64,{b64(f"r{r}.webp")}" x="{x+pd}" y="{pd}" width="{cw}" height="{ch}" clip-path="url(#v{i})"/>'
             f'<path d="M{x+18} {y-8}l14 8-14 8z" fill="{on}" stroke="{on}" stroke-width="2" stroke-linejoin="round"/><rect x="{x+44}" y="{y-3}" width="126" height="6" rx="3" fill="{on}" opacity=".3"/><rect class="pg f" style="animation-delay:{-i*1.7:.1f}s" x="{x+44}" y="{y-3}" width="126" height="6" rx="3" fill="{on}"/>')
    defs=''.join(f'<clipPath id="v{i}"><rect x="{i*(fw+g)+pd}" y="{pd}" width="{cw}" height="{ch}" rx="12"/></clipPath>' for i in range(len(R_)))
    so=json.loads(raw('social.json')); soc=lambda x,y:''.join(f'<g transform="translate({x+i*58} {y})"><rect width="46" height="46" rx="12" fill="{K}"/><path transform="translate(11 11)" d="{so[k]}" fill="{YEL}"/></g>' for i,k in enumerate(('instagram','tiktok','youtube')))
    L=('programming','and AI in Arabic')
    if not nar: z=fit(L,392,54); tx=acc(44,88,'I also teach',46,K)+''.join(big(44,150+i*52,s,z,K) for i,s in enumerate(L))+soc(44,244)+t(44,328,'@mahmoudalitech',23,K,700); vx,vw,sy=470,714,(h-fh)/2
    else: z=fit(L,510,60); tx=acc(36,70,'I also teach',48,K)+''.join(big(36,130+i*62,s,z,K) for i,s in enumerate(L))+soc(36,226)+t(224,258,'@mahmoudalitech',27,K,700); vx,vw,sy=0,584,328
    fade=.13 if not nar else .1
    css=f'.mq{{animation:mq 48s linear infinite}}@keyframes mq{{to{{transform:translateX({-span}px)}}}}.pg{{transform-origin:0 50%;animation:pg 13.6s linear infinite}}@keyframes pg{{from{{transform:scaleX(0)}}}}'
    return wrap(w,h,'I also teach programming and AI in Arabic',css,f'<defs>{defs}<clipPath id="r"><rect width="{w}" height="{h}" rx="20"/></clipPath><linearGradient id="fg"><stop offset="0" stop-color="#000"/><stop offset="{fade}" stop-color="#fff"/><stop offset="{1-fade}" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="z" maskUnits="userSpaceOnUse" x="{vx}" y="0" width="{vw}" height="{h}"><rect x="{vx}" width="{vw}" height="{h}" fill="url(#fg)"/></mask></defs><g clip-path="url(#r)"><rect width="{w}" height="{h}" fill="{YEL}"/><g mask="url(#z)"><g transform="translate({vx+20} {sy:.0f})"><g class="mq"><g id="a">{im}</g><use href="#a" x="{span}"/></g></g></g>{tx}</g>','@mahmoudalitech on Instagram, TikTok and YouTube')

# ---------- closing ----------
def end(nar):
    w,h=(1184,250) if not nar else (584,430)
    lg=lambda x,y,s:f'<g transform="translate({x} {y}) scale({s})" fill="{W_}"><g class="bl"><path d="{logo["bracket-open"]}"/></g>'+''.join(f'<path d="{logo[p]}"/>' for p in MP)+f'<g class="br"><path d="{logo["slash"]}"/><path d="{logo["bracket-close"]}"/></g></g>'
    ar=lambda x,y,s,a:t(x,y,'كن ذو هدف',s,YEL,700,a,'style="font-family:F,Fustat,sans-serif" direction="rtl"')
    if not nar: L=("Let’s build",'something together.'); z=fit(L,680,54); b=acc(48,62,'Thanks for visiting',38,YEL)+''.join(big(48,130+i*52,s,z,W_) for i,s in enumerate(L))+ar(48,226,28,'end')+lg(800,58,.32)
    else: L=("Let’s build",'something together.'); z=fit(L,512,56); b=acc(36,66,'Thanks for visiting',42,YEL)+''.join(big(36,140+i*50,s,z,W_) for i,s in enumerate(L))+ar(36,236,34,'end')+lg(130,268,.31)
    css='.bl{animation:bl 3s cubic-bezier(.65,0,.35,1) infinite alternate}@keyframes bl{to{transform:translateX(-38px)}}.br{animation:br 3s cubic-bezier(.65,0,.35,1) infinite alternate}@keyframes br{to{transform:translateX(38px)}}'
    return wrap(w,h,"Thanks for visiting. Let's build something together.",css,f'<rect width="{w}" height="{h}" rx="20" fill="#17395C"/>{b}','كن ذو هدف')

# ---------- section titles: accent word + big word ----------
TITLES=[('build','What I','build'),('work',"Where I’ve",'worked'),('tools','What I','work with'),('learn','What I’m','learning now'),('github','My year','on GitHub'),('creator','And when I','teach'),('together',"Let’s",'work together')]
def title(k,a,b,th):
    c='#0E2238' if th=='light' else '#FFFFFF'; ac=DEEP if th=='light' else YEL; z=46; az=36
    w1=width(SF,a,az*SK); x=round(w1+16); w=round(x+width(DF,b,z,DTR)+10)
    return w,wrap(w,72,f'{a} {b}','',acc(2,50,a,az,ac)+big(x,50,b,z,c))

# ---------- contact buttons ----------
def buttons():
    so=json.loads(raw('social.json')); fb=re.search(r' d="([^"]+)"',raw('icons/Facebook.svg')).group(1)
    base=lambda f,inner:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56"><rect width="56" height="56" rx="15" fill="{f}"/>{inner}</svg>'
    for n,f,ic in (('linkedin',BLUE,so['linkedin']),('instagram',COR,so['instagram']),('youtube',YEL,so['youtube']),('tiktok',CYA,so['tiktok']),('facebook',VIO,fb)): save('go-'+n,base(f,f'<path transform="translate(16 16)" d="{ic}" fill="{K}"/>'))
    save('go-email',base(GRN,f'<path d="M14 18h28v20H14zM14 19l14 11 14-11" fill="none" stroke="{K}" stroke-width="3.4" stroke-linejoin="round"/>'))
    save('go-website',base('#17395C',mark(-1.6,14.3,.0637*.9,W_)))

if __name__=='__main__':
    for th in T:
        for nar in (0,1):
            sfx=f'-{th}'+('-mobile' if nar else ''); save('hero'+sfx,hero(th,nar)); save('keys'+sfx,keys(th,nar))
    for nar in (0,1):
        s='-mobile' if nar else ''; save('build'+s,build(nar)); save('learn'+s,learn(nar)); save('experience'+s,exp(nar)); save('creator'+s,creator(nar)); save('end'+s,end(nar))
    buttons()
    for k,a,b in TITLES:
        for th in T: _,v=title(k,a,b,th); save(f'title-{k}-{th}',v)
