import re,json,os,sys,shutil,glob
sys.path.insert(0,'/tmp')
from b9pad import cover3
from PIL import Image,ImageFilter
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
OUT='/home/claude/send_b0_9dic';shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT)
Z='/tmp/z9/cen/'
txt=open([x for x in glob.glob(Z+'*.txt') if not x.endswith('list9.txt')][0],encoding='utf-8').read()
items=re.findall(r'^9/12/2026, (.*?) - [^:]*: ‎(\S+\.jpg) \(archivo adjunto\)\n(.*)',txt,re.M)
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
def tstr(z):
    out=[];run=[]
    for n in z:
        if run and n==run[-1]+1:run.append(n)
        else:
            if run:out.append(run)
            run=[n]
    if run:out.append(run)
    return ' / '.join(('%dEUR'%r[0]) if len(r)==1 else ('%dEUR al %dEUR'%(r[0],r[-1]) if len(r)>2 else '%dEUR-%dEUR'%(r[0],r[-1])) for r in out)
def parse_z(raw):
    raw=raw.upper()
    m=re.search(r'(?:HOMBRE|DAMA)\s+(\d\d(?:,\s?\d\d)+)',raw)
    if m:return [int(x) for x in re.findall(r'\d\d',m[1])]
    z=[]
    for q in re.finditer(r'(?:DAMA Y HOMBRE|HOMBRE Y DAMA|DAMA|HOMBRE)\s+DEL\s+(\d+)\s*(?:AL|A)\s+(\d+)',raw):z+=list(range(int(q[1]),int(q[2])+1))
    if z:return sorted(set(z))
    m=re.search(r'(?:DAMA|HOMBRE)\s+SOLO\s+(?:DEL\s+)?([\d, Y]+)',raw)
    if m:return [int(x) for x in re.findall(r'\d\d',m[1])]
    m=re.search(r'(?:DAMA|HOMBRE)\s+(\d\d)\b',raw)
    return [int(m[1])] if m else None
def ref_of(cap):
    c=cap.strip();m=re.search(r'(?:RF\s*)(\d{5})',c) or re.search(r'(\d{5})\D*$',c);return m[1] if m else None
def price_of(cap):
    m=re.search(r'(\d{2,3})\.0{3}',cap);return int(m[1]) if m else None
b0={}
for d in D:
    if d['b']=='B0':
        for q in d['r']:b0.setdefault(q,[]).append(d)
INFO={'02823':('Adidas','blanco y gris'),'02847':('New Balance 9060','crema y gris'),'02836':('Air Jordan 3','azul jean y negro'),
'02843':('Chancla Nike','blanco y negro'),'02842':('Chancla Nike','negro'),'02739':('Chancla Nike SB','blanco y gris'),'02757':('Chancla Nike','negro'),
'02776':('Chancla Nike','crema y café'),'02750':('Chancla Burberry','negro'),'02772':('Chancla Burberry','beige'),'02771':('Chancla Burberry','gris oscuro'),
'02773':('Chancla Burberry','negro'),'02186':('Air Jordan 4','negro y gris'),'02770':('Chancla Burberry','café oscuro'),'02561':('Air Jordan 6','negro y rojo')}
def brand(n):
    for b in('Louis Vuitton','Burberry','Jordan','Adidas','Nike','New Balance'):
        if b.lower() in n.lower():return b
    return 'Otras'
def thumb(src,out,W=640,H=800):
    im=Image.open(src).convert('RGB');bg=im.copy();s=max(W/bg.width,H/bg.height);bg=bg.resize((int(bg.width*s)+1,int(bg.height*s)+1),Image.LANCZOS)
    bg=bg.crop(((bg.width-W)//2,(bg.height-H)//2,(bg.width-W)//2+W,(bg.height-H)//2+H)).filter(ImageFilter.GaussianBlur(W*0.037))
    s=min(W/im.width,H/im.height);fg=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);bg.paste(fg,((W-fg.width)//2,(H-fg.height)//2));bg.save(out,quality=90)
new=[];caps=[];rep=[];seen={}
for tm,img,cap in items:
    ref=ref_of(cap)
    if not ref:continue
    z=parse_z(cap);L=price_of(cap)
    if ref in b0 and not (ref in seen):
        for e in b0[ref]:
            if z:e['z']=z;e['t']=tstr(z)
            e['d']='9/12';e.pop('a',None);e.pop('h',None)
        rep.append(ref);seen[ref]=1;continue
    if ref in b0:  # ya visto hoy: actualizar a la última mención
        for e in b0[ref]:
            if z:e['z']=z;e['t']=tstr(z)
        continue
    if ref in seen:continue
    raw=cap.upper();g='DH' if ('DAMA Y HOMBRE' in raw or 'HOMBRE Y DAMA' in raw) else ('H' if 'HOMBRE' in raw else 'D')
    name,col=INFO[ref];t=tstr(z);fn='%s-%s.jpg'%(ref,g);sn,si=slot()
    e=dict(f=fn,b='B0',n=name,r=[ref],t=t,c=col,z=z,g=g,m=brand(name),s=sn,i=si,u=u,d='9/12');new.append(e);byf[fn]=e;seen[ref]=1
    path='%s/%02d_%s'%(OUT,len(caps)+1,fn);cover3(Z+img,'%s/%s'%(fn[:-4],t.lower()),path)
    thumb(path,'p/'+fn)
    caps.append(dict(f=fn,fn=os.path.basename(path),lista=L,cap='*%s* Ref _%s_\n*$%d.000*\n*%s*\n~%s~'%(name,ref,L+5,t,col)))
D+=new
TW,TH=420,525
for sn in sorted({e['s'] for e in new}):
    sh=Image.new('RGB',(4*TW,3*TH),'white')
    for d in D:
        if d['s']==sn:
            im=Image.open('p/'+d['f']).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);i=d['i'];sh.paste(im,((i%4)*TW+(TW-im.width)//2,(i//4)*TH+(TH-im.height)//2))
    sh.save('s/%03d.jpg'%sn,quality=66,optimize=True)
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(caps,open('/tmp/caps_b0_0912.json','w'),ensure_ascii=False)
print('nuevas',len(new),'reposts',len(rep))
for c in caps:print(c['fn'],'|',c['cap'].replace('\n',' / '))
