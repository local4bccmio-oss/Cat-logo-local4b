import re,json,os,datetime as dt
exec(open('updcat_b3b4b5_2211.py').read().split("os.chdir")[0])
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
def pub(C):return C+20 if C<=65 else C+15
def costo(L):return L if L<=50 else L-10
COL="""blanco|gris azulado y gris|crema, beige y verde|crema y rosado palo|fucsia y crema|gris oscuro y negro|crema, beige y azul petróleo|café, beige y crema|blanco y verde|negro y blanco|negro, gris y blanco|negro y cobre|blanco|blanco, azul y morado|blanco, verde y plateado
gris claro y crema|crema y vinotinto|blanco y gris|crema y amarillo claro|café claro y beige|beige y café|beige y café claro|café chocolate|café y gris|azul claro y crema|gris y gris claro|gris claro y crema|gris claro y blanco|gris y gris claro|beige y crema
negro, gris y plateado|rosado y crema|negro y gris|negro|negro|beige, crema y gris|rosado claro y gris|blanco y negro|blanco|blanco y rosado claro|café grisáceo|rosado palo y café|crema|negro|rosado claro
vinotinto|blanco y rojo|gris azulado|negro y plateado|rojo y blanco|rosado|gris claro y plateado|negro y dorado|negro|rojo y negro|rojo y blanco|blanco y multicolor|azul grisáceo, negro y rojo|azul claro y blanco|negro y blanco
gris|negro y verde neón|blanco y vinotinto|blanco y gris|blanco y negro|gris y blanco|gris verdoso y blanco|negro y blanco|blanco, negro y beige|gris claro y crema|blanco y rosado|negro y blanco|blanco y negro|blanco, crema y estampado animal|crema
negro y blanco|negro|negro|rosado claro y gris|rosado salmón|blanco, gris y plateado|negro, azul y morado|plateado y crema|beige, crema y negro|blanco, lila y crema|negro, gris y crema|lila, rosado y blanco|negro, gris y blanco|rojo brillante|verde oscuro y blanco
verde, verde menta y rosado claro|blanco y vinotinto|negro charol, blanco y gris|gris, blanco y terracota|crema y café|azul celeste y blanco|blanco y beige|gris claro, crema y amarillo|blanco y vinotinto|blanco y rosado claro|negro charol|negro y blanco|beige y negro|rosado y blanco|rojo y vinotinto
azul claro, blanco y negro|azul oscuro, morado y blanco|azul oscuro, vinotinto y gris|crema y gris claro|negro y naranja|beige y café|blanco, negro y azul|negro|negro|gris topo y negro|café claro y negro|blanco y morado|blanco y rojo|blanco, verde y goma|verde militar y negro
blanco, rosado y turquesa"""
COLS=[c for line in COL.split('\n') for c in line.split('|')]
P=json.load(open('/tmp/w/b4_new_u.json'));assert len(COLS)==len(P),(len(COLS),len(P))
def clean(b):
    n=re.match(r'\*?[^\w]*([^*|]*)',b.strip()).group(1)
    n=re.sub(r'[^\w\s\.\-]','',n).strip()
    n=' '.join(w if w.isupper() and len(w)>1 else w.capitalize() for w in n.split())
    for a,bb in(('Af1','AF1'),('Tl','TL'),('Bw','BW'),('Se','SE'),('R3','R3'),('Gore','Gore'),('Jordan R3','Jordan Retro 3')):
        n=re.sub(r'\b%s\b'%a,bb,n)
    return n
def brand(n):
    l=n.lower()
    for k,b in(('new balance','New Balance'),('louis','Louis Vuitton'),('jordan','Jordan'),('nike','Nike'),('adidas','Adidas')):
        if k in l:return b if b!='Jordan' else 'Jordan'
    return 'Otras'
def parse_sizes(b):
    m=re.search(r'Euro\s*([\d ,yal]+)',b)
    s=m.group(1);z=set()
    for a,c in re.findall(r'(\d\d)\s*al\s*(\d\d)',s):z|=set(range(int(a),int(c)+1))
    s2=re.sub(r'(\d\d)\s*al\s*(\d\d)',' ',s)
    for a in re.findall(r'\d\d',s2):z.add(int(a))
    return sorted(z)
def runs_old(z):
    out=[];i=0
    while i<len(z):
        j=i
        while j+1<len(z) and z[j+1]==z[j]+1:j+=1
        out.append('%dEUR al %dEUR'%(z[i],z[j]) if j>i else '%dEUR'%z[i]);i=j+1
    return ' - '.join(out)
def pricesOf(p):
    b=p['b'];pd=ph=None
    m=re.search(r'🌸\s*Precio:\s*\*?_?\$?(\d+)',b);n=re.search(r'💪🏻\s*Precio:\s*\*?_?\$?(\d+)',b)
    if m and n:return int(m.group(1)),int(n.group(1))
    v=p['p']
    if v is None:v=int(re.search(r'Precio:\s*\*?_?\$?(\d+)',b).group(1))
    return v,v
def runs(z):return tstr(z)
def make2(src,label,out,W,H,crop=0.0):
    if '\n' not in label:return make(src,label,out,W,H,crop)
    im=Image.open(src).convert('RGB')
    if crop:im=im.crop((0,int(im.height*crop),im.width,im.height))
    bg=im.copy();s_=max(W/bg.width,H/bg.height);bg=bg.resize((int(bg.width*s_)+1,int(bg.height*s_)+1),Image.LANCZOS)
    bg=bg.crop(((bg.width-W)//2,(bg.height-H)//2,(bg.width-W)//2+W,(bg.height-H)//2+H)).filter(ImageFilter.GaussianBlur(W*0.037))
    s_=min(W/im.width,H/im.height);fg=im.resize((round(im.width*s_),round(im.height*s_)),Image.LANCZOS)
    x=(W-fg.width)//2;y=(H-fg.height)//2;bg.paste(fg,(x,y))
    d=ImageDraw.Draw(bg);f=ImageFont.truetype(FT,round(W*0.034));L=label.split('\n')
    tw=max(d.textlength(t,font=f) for t in L);pad=round(W*0.022);lh=round(f.size*1.5);bh=lh*len(L)+round(f.size*0.4)
    x0,y0=x+14*W//1080,y+14*W//1080;d.rounded_rectangle((x0,y0,x0+tw+2*pad,y0+bh),radius=round(lh*.3),fill='white')
    for i,t in enumerate(L):d.text((x0+pad,y0+round(f.size*0.2)+lh*(i+.5)),t,font=f,fill='black',anchor='lm')
    bg.save(out,quality=90);return bg
SC='/tmp/w/sc30/';os.makedirs(SC,exist_ok=True)
new=[];caps=[]
def addnew(e,src,lab,cap,cajaC,cajalbl):
    sn,si=slot();e.update(s=sn,i=si,u=u);assert e['f'] not in byf,e['f']
    make2(src,lab,'p/'+e['f'],640,800,0.125);k=len(caps)+1
    make2(src,lab,SC+'%02d_%s'%(k,e['f']),1080,1350,0.125)
    caps.append(dict(f=e['f'],fn='%02d_%s'%(k,e['f']),cap=cap,caja=cajaC,lbl=cajalbl));new.append(e);byf[e['f']]=e
for idx,p in enumerate(P):
    refs=p['refs'];b=p['b'];z=parse_sizes(b);caja='Disponible' in b;promo='No Cambi' in b
    name=clean(b);col=COLS[idx];pd,ph=pricesOf(p)
    pair=len(refs)==2
    if pair:
        zD=[x for x in z if x<=39];zH=[x for x in z if x>=40]
        if not zD or not zH:   # solo un lado con foto de par
            pass
        f='4%s-D_%s-H.jpg'%(refs[0],refs[1]);r=['4'+refs[0],'4'+refs[1]];g='DH';t=' / '.join(x for x in (runs(zD),runs(zH)) if x)
        lab='4%s-D / 4%s-H\n%s'%(refs[0],refs[1],t)
        code='4%s / 4%s'%(refs[0],refs[1])
        cD,cH=costo(pd),costo(ph)
        if pd==ph:price='*$%d.000*'%pub(cD)
        else:price='*$%d.000 dama / $%d.000 hombre*'%(pub(cD),pub(cH))
        cajaC=cD+5 if caja else None
        cajalbl='dama y hombre'
        if 'solo dama' in b:cajalbl='dama'
    else:
        g='N' if max(z)<=35 else ('D' if max(z)<=39 else 'H')
        if min(z)<40<=max(z):g='D'
        f='4%s-%s.jpg'%(refs[0],g);r=['4'+refs[0]];t=runs(z);lab='%s/%s'%(f[:-4],t.lower())
        code=r[0];price='*$%d.000*'%pub(costo(pd));cajaC=costo(pd)+5 if caja else None
        cajalbl={'D':'dama','H':'hombre','N':'niño'}[g]
    e=dict(f=f,b='B4',n=name,r=r,t=t,c=col,z=z,g=g,m=brand(name),d='30/11')
    if caja:e['x']=1
    cap='*%s* Ref _%s_\n%s\n*%s*\n~%s~'%(name,code,price,t,col)
    if caja:cap+='\n📦 _$%d.000 por caja_'%cajaC
    if promo:cap+='\n❌ _No cambio, no garantía_'
    addnew(e,'/tmp/b4x/'+p['f'],lab,cap,cajaC,cajalbl)
# reposts
allP=json.load(open('/tmp/w/b4_3011n.json'));byr={}
for d in D:
    if d['b']=='B4':
        for r in d['r']:byr[r]=d
rep=0
for p in allP:
    if not all('4'+r in byr for r in p['refs']):continue
    z=parse_sizes(p['b']);caja='Disponible' in p['b']
    for r in p['refs']:
        d=byr['4'+r];d['d']='30/11';d.pop('a',None);d.pop('h',None)
        if caja:d['x']=1
        if len(d['r'])==1 and z:
            zz=[n for n in z if n<=39] if d['g']=='D' else ([n for n in z if n>=40] if d['g']=='H' else z)
            if zz and zz!=d['z']:d['z']=zz;d['t']=tstr(zz) if False else runs(zz)
    rep+=1
AG=dt.date(2026,11,26);na=0
for d in D+new:
    if d['b']=='B4' and d.get('d') and not d.get('a'):
        q=dt.date(2026,int(d['d'][3:5]),int(d['d'][:2]))
        if q<=AG:d['a']=1;na+=1
D+=new
TW,TH=420,525
for sn in sorted({e['s'] for e in new}):
    sh=Image.new('RGB',(4*TW,3*TH),'white')
    for d in D:
        if d['s']==sn:
            im=Image.open('p/'+d['f']).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);i=d['i'];sh.paste(im,((i%4)*TW+(TW-im.width)//2,(i//4)*TH+(TH-im.height)//2))
    sh.save('s/%03d.jpg'%sn,quality=66,optimize=True)
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(caps,open('/tmp/w/caps_b4_3011n.json','w'),ensure_ascii=False)
print('nuevas',len(new),'reposts',rep,'agotado',na,'cajas',sum(1 for c in caps if c['caja']))
for c in caps:print(c['fn'],'|',c['cap'].replace('\n',' / '))
