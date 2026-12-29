import base64,io,re,os,json,sys
from fontTools import subset
from fontTools.ttLib import TTFont
from html import escape
HERE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'src')
def raw(p): return open(f'{HERE}/{p}').read()
def b64(p): return base64.b64encode(open(f'{HERE}/{p}','rb').read()).decode()
logo=dict(re.findall(r'<path id="([^"]+)" d="([^"]+)"',raw('logo.svg'))); MP=('m-drop','m-stem-1','m-stem-2')
INK,BLUE,DEEP='#10243A','#84B2D1','#2F6690'
YEL,CYA,VIO,COR,GRN='#FFC93C','#5CD0D6','#A892F5','#FF8A6B','#6ED3A3'   # yellow from the reels, violet and cyan from the logo artwork
T={'light':dict(bg='#E9F0F6',plate='#D3E0EB',ink=INK,mut='#456078',line='#B4C8D9',none='#D3DFE9',acc=DEEP),
   'dark':dict(bg='#10243A',plate='#0B1929',ink='#FFFFFF',mut='#A9C1D6',line='#2B4766',none='#1C3650',acc=BLUE)}
# English titles: Archivo Black for big words, Kaushan Script for short accent words. Arabic stays Fustat.
DF,SF,DTR,SK='ArchivoBlack','KaushanScript',-.022,1.02
_ad={}
def width(f,s,size,tr=0):
    if f not in _ad: ft=TTFont(f'{HERE}/{f}-Regular.ttf'); _ad[f]=(ft.getBestCmap(),ft['hmtx'],ft['head'].unitsPerEm)
    c,h,u=_ad[f]; return sum(h[c[ord(x)]][0] for x in s)/u*size+tr*size*len(s)
def big(x,y,s,size,fill,extra=''): return f'<text class="di" x="{x}" y="{y}" font-size="{size:.1f}" fill="{fill}" letter-spacing="{DTR*size:.2f}" {extra}>{escape(s)}</text>'
def acc(x,y,s,size,fill,extra=''): return f'<text class="sc" x="{x}" y="{y}" font-size="{size*SK:.1f}" fill="{fill}" {extra}>{escape(s)}</text>'
def fit(lines,w,mx): return min([mx]+[w/width(DF,s,1,DTR) for s in lines])
def fonts(s):
    from html import unescape
    mono=unescape(''.join(re.findall(r'class="mo[^>]*>(.*?)</text>',s))); mono=re.sub(r'<[^>]*>','',mono)
    txt=''.join(re.findall(r'>([^<]*)<',s)); css=''
    lat=''.join(c for c in txt if ord(c)<0x600)+' '; ar=''.join(c for c in txt if ord(c)>=0x600)
    for fam,w,f,tx in [('J',500,'plus-jakarta-sans-latin-500-normal.woff2',lat),('J',700,'plus-jakarta-sans-latin-700-normal.woff2',lat)]+([('F',700,'fustat-arabic-700-normal.woff2',ar+' ')] if ar else [])+[(fam,400,f+'-Regular.ttf',tx) for fam,f,cl in (('D',DF,'di'),('S',SF,'sc')) if (tx:=''.join(re.findall(r'class="'+cl+r'"[^>]*>([^<]*)<',s)))]+([('O',500,'jetbrains-mono-Medium.woff2',mono+' '),('O',700,'jetbrains-mono-Bold.woff2',mono+' ')] if mono else []):
        o=subset.Options(); o.flavor='woff2'; o.notdef_outline=True
        if fam in 'DS': o.name_IDs=[]
        if fam=='O': o.layout_features=[]
        if fam=='J': o.layout_features=['kern','liga','tnum']
        ft=TTFont(f'{HERE}/{f}',recalcTimestamp=False); z=subset.Subsetter(o); z.populate(text=tx); z.subset(ft); b=io.BytesIO(); ft.flavor='woff2'; ft.save(b)
        css+=f"@font-face{{font-family:{fam};font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(b.getvalue()).decode()}) format('woff2')}}"
    return css
def t(x,y,s,size,fill,w=500,anchor='start',extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}" {extra}>{escape(str(s))}</text>'
def wrap(w,h,title,css,body,desc=''):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title+". "+desc)}"><style>@@F@@text{{font-family:J,"Plus Jakarta Sans",system-ui,sans-serif}}.di{{font-family:D}}.sc{{font-family:S}}.f{{transform-box:fill-box}}{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{body}</svg>'
    return s.replace('@@F@@',fonts(s))
def mark(x,y,s,fill,parts=MP): return f'<g transform="translate({x} {y}) scale({s})" fill="{fill}">'+''.join(f'<path d="{logo[p]}"/>' for p in parts)+'</g>'
_n=[0]
def icon(name,x,y,sz):
    s=raw(f'icons/{name}.svg'); _n[0]+=1; k=f'i{_n[0]}_'
    vb=re.search(r'viewBox="([^"]+)"',s).group(1); body=re.sub(r'^.*?<svg[^>]*>|</svg>\s*$','',s,flags=re.S); at=re.search(r'<svg([^>]*)>',s,re.S).group(1); fl=re.search(r'fill="[^"]*"',at)
    body=re.sub(r'id="([^"]+)"',lambda m:f'id="{k}{m[1]}"',body); body=re.sub(r'url\(#([^)]+)\)',lambda m:f'url(#{k}{m[1]})',body); body=re.sub(r'href="#([^"]+)"',lambda m:f'href="#{k}{m[1]}"',body)
    pre=''
    if name in('Playwright','Zustand'): pre=f'<rect x="{x}" y="{y}" width="{sz}" height="{sz}" rx="{sz*.234:.1f}" fill="#242938"/>'; x+=sz*.16;y+=sz*.16;sz*=.68
    return f'{pre}<svg x="{x:.1f}" y="{y:.1f}" width="{sz:.1f}" height="{sz:.1f}" viewBox="{vb}" {fl.group(0) if fl else ""}>{body}</svg>'
