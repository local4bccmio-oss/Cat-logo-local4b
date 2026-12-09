import re,json,os,sys
exec(open('/home/claude/cat-logo-local4b/public/updcat_b3b4b5_2211.py').read().split("os.chdir")[0])
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
SC='/home/claude/b5send8/'
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
P=json.load(open('/tmp/fym/posts_all.json'));bf={x[0]:x for x in P}
NI=json.load(open('/tmp/fym/new_idx.json'))
LV='Louis Vuitton';AD='Adidas';NK='Nike';JD='Jordan'
INF={0:('Nike SB',NK,'rosado y blanco'),3:('Adidas Super Star',AD,'blanco y negro'),4:('Nike TN',NK,'blanco'),5:('Nike TN',NK,'negro'),
7:('Jordan Retro 4',JD,'azul claro y blanco'),8:('Jordan Retro 4',JD,'beige'),9:('Jordan Retro 4',JD,'blanco y rosado'),10:('Retro 4 Kaws',JD,'gris'),
11:('Nike Cortez',NK,'azul claro'),12:('Nike AF1 Gamuza',NK,'rojo'),13:('Nike AF1 Gamuza',NK,'azul navy'),
14:('Terrex Freehiker',AD,'verde militar y negro'),15:('Terrex Freehiker',AD,'gris oscuro y blanco'),16:('Terrex Freehiker',AD,'negro y blanco'),17:('Terrex Freehiker',AD,'verde menta y lila'),
18:('Louis Vuitton Trainer 54',LV,'verde menta y naranja'),19:('Louis Vuitton Trainer 54',LV,'blanco y azul oscuro'),20:('Louis Vuitton Trainer 54',LV,'blanco y rojo'),21:('Louis Vuitton Trainer 54',LV,'negro y gris'),
22:('Louis Vuitton Trainer 54',LV,'blanco'),23:('Louis Vuitton Trainer 54',LV,'blanco y gris'),24:('Louis Vuitton Trainer 54',LV,'negro y blanco'),25:('Louis Vuitton Trainer 54',LV,'blanco y azul'),
26:('Louis Vuitton Trainer 54',LV,'blanco y amarillo'),27:('Louis Vuitton Trainer',LV,'blanco y verde menta'),28:('Louis Vuitton Trainer 54',LV,'mostaza'),29:('Louis Vuitton Trainer 54',LV,'blanco y naranja'),30:('Louis Vuitton Trainer 54',LV,'café y beige'),
31:('Adidas Terrex',AD,'beige y gris'),32:('Adidas Terrex',AD,'gris, negro y naranja'),33:('Adidas Terrex',AD,'negro y blanco'),34:('Adidas Terrex',AD,'azul y gris'),35:('Adidas Terrex',AD,'blanco y negro'),
36:('Boss','Otras','negro y blanco'),37:('Boss','Otras','beige y naranja'),38:('Boss','Otras','blanco, verde y naranja'),39:('Boss','Otras','azul oscuro y beige'),40:('Boss','Otras','blanco'),41:('Boss','Otras','negro'),
42:('Louis Vuitton Runner',LV,'negro'),43:('Louis Vuitton Runner',LV,'beige y café'),44:('Louis Vuitton Runner',LV,'gris'),
45:('Nike Air Ultra Off White',NK,'negro'),46:('Nike Air Ultra Off White',NK,'negro y gris'),47:('Nike Air Ultra Off White',NK,'negro y rojo'),48:('Nike Air Ultra Off White',NK,'blanco'),49:('Nike Air Ultra Off White',NK,'rojo')}
def psz(s):
    z=[]
    for tk in s.split('-'):
        m=re.match(r'\s*(\d+)\s*al\s*(\d+)',tk)
        if m:z+=list(range(int(m[1]),int(m[2])+1))
        else:z.append(int(re.match(r'\s*(\d+)',tk)[1]))
    return sorted(set(z))
def dk(s):a,b=s.split('/');return (int(b),int(a))
def setd(e,d):
    if dk(d)>dk(e.get('d') or '1/1'):e['d']=d
    e.pop('a',None)
caps=[];new=[];rep=[]
newfiles={i for i,_,_ in NI}
# 1) reposts: any post 7/12-8/12 whose refs already exist (by ref set / contained)
for x in P:
    mt=re.match(r'(\d+)/(\d+)',x[1] or '')
    if not mt or x[1].split()[0] not in('7/12','8/12'):continue
    t=' '.join(l for l in x[2] if l.strip());m=re.search(r'Ref:\s*([\d-]+)',t)
    if not m:continue
    refs=['5'+r for r in m[1].split('-')];dd=x[1].split()[0]
    for e in D:
        if e['b']=='B5' and set(e['r'])&set(refs) and (set(e['r'])==set(refs) or len(refs)==1 and refs[0] in e['r'] or len(refs)==2 and set(refs)&set(e['r'])):
            setd(e,dd);rep.append(e['f'])
# 2) nuevas
for n,(i,fn0,tm) in enumerate(NI):
    if i not in INF:continue
    p=bf[fn0];t=' '.join(l for l in p[2] if l.strip());m=re.search(r'Ref:\s*([\d-]+)',t);refs5=m[1].split('-')
    name,mar,col=INF[i];lista=int(re.search(r'(?i)precio[^\d]*(\d+)\.000',t)[1])
    cj=re.search(r'(?i)CAJA\W*(\d+)\.000',t);cj=int(cj[1]) if cj else 0
    z=psz(re.search(r'\(\s*(?i:euro)\s*([^)]*)\)',t)[1]);cost=lista-10;Pb=cost+(20 if cost<=65 else 15)
    if len(refs5)==2:
        g='DH';f='5%s-D_%s-H.jpg'%tuple(refs5);refs=['5'+x for x in refs5]
        zD=[x for x in z if x<=39];zH=[x for x in z if x>=40];tt=' / '.join(x for x in(tstr(zD),tstr(zH)) if x)
        parts=[]
        if zD:parts.append('5%s-D/%s'%(refs5[0],tstr(zD).lower()))
        if zH:parts.append('%s-H/%s'%(refs5[1],tstr(zH).lower()))
        lab='  '.join(parts);refl='%s / %s'%tuple(refs)
    else:
        g='D' if max(z)<=39 else 'H';code='5'+refs5[0];f='%s-%s.jpg'%(code,g);refs=[code];tt=tstr(z);lab='%s-%s/%s'%(code,g,tt.lower());refl=code
    if f in byf:f=f.replace('.jpg','_b.jpg');lab=lab  # duplicado de ref
    assert f not in byf,f
    src='/tmp/fym/'+fn0;im=Image.open(src).convert('RGB');cp='/tmp/b5c/'+fn0;im.crop((0,0,im.width,im.height-170)).save(cp,quality=95)
    fn='%03d_%s'%(len(caps)+1,f)
    make(cp,lab,SC+fn,1080,1350,0)
    sn,si=slot();e=dict(f=f,b='B5',n=name,r=refs,t=tt,c=col,z=z,g=g,m=mar,s=sn,i=si,u=u,d=p[1].split()[0])
    if cj:e['x']=1
    make(cp,lab,'p/'+f,640,800,0);new.append(e);byf[f]=e
    cap='*%s* Ref _%s_\n*$%d.000*\n*%s*\n~%s~'%(name,refl,Pb,tt,col)
    if cj:cap+='\n📦 _$%d.000 por caja_'%cj
    caps.append(dict(f=f,fn=fn,cap=cap,cj=cj,g=g,n=len(refs),lista=lista,ref=refl))
D+=new
TW,TH=420,525
for sn in sorted({e['s'] for e in new}):
    sh=Image.new('RGB',(4*TW,3*TH),'white')
    for d in D:
        if d['s']==sn:
            im=Image.open('p/'+d['f']).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);i=d['i'];sh.paste(im,((i%4)*TW+(TW-im.width)//2,(i//4)*TH+(TH-im.height)//2))
    sh.save('s/%03d.jpg'%sn,quality=66,optimize=True)
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
os.makedirs('/tmp/w2',exist_ok=True);json.dump(caps,open('/tmp/w2/caps_b5_0812.json','w'),ensure_ascii=False)
print('nuevas',len(new),'cajas',sum(1 for c in caps if c['cj']),'reposts',len(set(rep)))
for c in caps:print(c['fn'],'|',c['cap'].replace('\n',' / '))
