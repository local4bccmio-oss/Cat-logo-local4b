import re,json,os,sys
exec(open('/home/claude/cat-logo-local4b/public/updcat_b3b4b5_2211.py').read().split("os.chdir")[0])
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
SC='/home/claude/b5send11/'
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
P=json.load(open('/tmp/fym/ph11b.json'))
AD='Adidas';NK='Nike';JD='Jordan';NB='New Balance';LV='Louis Vuitton';PU='Puma'
# idx: (nombre, marca, color)  -- solo captioned, nuevos
INF={0:('Nike TN Plus 7',NK,'negro'),2:('Champion Essentials','Champion','plateado y blanco'),3:('Champion Essentials','Champion','blanco y verde'),
4:('Skechers Slip-Ins','Skechers','blanco, rosado y amarillo'),5:('AF1 Florette',NK,'blanco'),12:('Retro 1 Space Jam',JD,'negro'),13:('Nike Infinity',NK,'negro y blanco'),
14:('New Balance Hierro',NB,'naranja y café'),17:('Timberland','Timberland','negro'),18:('Nike Free Metcon',NK,'negro'),19:('Jordan Retro 4',JD,'negro'),
20:('Adidas Samba',AD,'rosado y blanco'),21:('Adidas Samba',AD,'vinotinto y blanco'),22:('Adidas Samba',AD,'rosado'),23:('Adidas Samba',AD,'blanco y negro'),24:('Adidas Samba',AD,'negro y blanco'),
25:('Adidas Samba',AD,'blanco y caramelo'),26:('Adidas Samba Plataforma Jean',AD,'azul jean'),28:('Adidas Samba Plataforma',AD,'blanco y negro'),
29:('Adidas Spezial',AD,'verde menta y gris'),30:('Adidas Spezial',AD,'café y rosado'),31:('Adidas Gazelle',AD,'blanco y azul oscuro'),
32:('Adidas Forum',AD,'blanco y gris'),33:('Adidas Forum',AD,'crema'),34:('Adidas Forum',AD,'blanco, azul y rosado'),
35:('Nike AF1 San Valentín',NK,'blanco y rosado'),37:('Nike AF1 Bigbang',NK,'beige y gris'),38:('Adidas Súper Star',AD,'blanco y rosado'),39:('Adidas Súper Star',AD,'blanco y vinotinto'),
40:('Louis Vuitton Skate',LV,'blanco y café'),41:('Louis Vuitton Skate',LV,'café oscuro'),42:('Louis Vuitton Skate',LV,'beige'),
43:('Jordan Retro 3 Fragment',JD,'blanco y negro'),45:('Jordan Retro 3',JD,'blanco y gris'),46:('Jordan Retro 3',JD,'beige y café'),47:('Jordan Retro 3',JD,'blanco, verde y naranja'),
48:('Jordan Retro 3',JD,'negro y azul turquesa'),49:('Jordan Retro 3',JD,'blanco y gris'),51:('Jordan Retro 3',JD,'beige y gris'),53:('Jordan Retro 3',JD,'beige y blanco'),
54:('Nike Air Max 90',NK,'beige y rosado'),55:('New Balance 550',NB,'blanco y gris'),57:('New Balance 550',NB,'blanco y azul claro'),59:('New Balance 550',NB,'negro y blanco'),
60:('New Balance 550',NB,'blanco y verde'),61:('New Balance 550',NB,'blanco'),64:('New Balance 9060',NB,'gris y beige'),65:('New Balance 9060',NB,'beige y rosado'),66:('New Balance 9060',NB,'gris y verde menta'),
69:('Nike SB San Valentín',NK,'blanco y rosado'),72:('Adidas Supernova',AD,'rosado y blanco'),73:('Adidas Supernova',AD,'blanco y gris'),74:('Adidas Supernova',AD,'blanco y gris'),75:('Adidas Supernova',AD,'blanco y gris'),
76:('Adidas Supernova',AD,'negro y blanco'),78:('Adidas Supernova',AD,'blanco y verde'),79:('Adidas Supernova',AD,'negro y gris'),80:('Adidas Supernova',AD,'blanco y negro'),81:('Adidas Supernova',AD,'gris oscuro'),
82:('Dolce Gabbana','Otras','blanco'),84:('Nike V5R',NK,'blanco y plateado'),85:('Nike V5R',NK,'blanco y celeste'),88:('Nike V5R',NK,'gris y plateado'),89:('Nike V5R',NK,'blanco y plateado'),
91:('Nike V5R',NK,'gris'),92:('Nike Intrlk',NK,'blanco'),93:('Nike Intrlk',NK,'negro y blanco'),
94:('Puma Court',PU,'blanco y azul'),96:('Puma Court',PU,'blanco y beige'),98:('Puma Court',PU,'blanco y negro'),100:('Puma Court',PU,'blanco y verde'),102:('Puma Court',PU,'negro y blanco'),104:('Puma Court',PU,'blanco y rosado'),
105:('Adidas Superbounce',AD,'blanco y lila'),106:('Adidas Superbounce',AD,'negro y blanco'),108:('Adidas Superbounce',AD,'blanco y beige'),110:('Adidas Superbounce',AD,'verde menta'),112:('Adidas Superbounce',AD,'blanco y rojo'),113:('Adidas Superbounce',AD,'blanco, gris y azul'),
114:('Nike Vomero 18',NK,'negro'),116:('Nike Vomero 18',NK,'verde y negro'),117:('Nike Vomero 18',NK,'blanco'),119:('Nike Vomero 18',NK,'blanco y azul claro'),121:('Nike Vomero 18',NK,'negro y verde neón'),
122:('Louis Vuitton Classic',LV,'negro'),123:('Louis Vuitton Classic',LV,'blanco y azul oscuro')}
# con detalle/defecto: no se publican (solo precio de cuadre)
DET={1,6,7,9,15,16}
def psz(s):
    z=[]
    for tk in s.split('-'):
        m=re.match(r'\s*(\d+)\s*al\s*(\d+)',tk)
        if m:z+=list(range(int(m[1]),int(m[2])+1))
        else:z.append(int(re.match(r'\s*(?:[A-Za-z]{0,2})(\d+)',tk)[1]))
    return sorted(set(z))
def dk(s):a,b=s.split('/');return (int(b),int(a))
def setd(e,d):
    if dk(d)>dk(e.get('d') or '1/1'):e['d']=d
    e.pop('a',None)
caps=[];new=[];rep=[];cuadre=[]
for i,o in enumerate(P):
    t=o['cap']
    if not t:continue
    m=re.search(r'Ref:\s*([\d-]+)',t)
    if not m:continue
    refs5=m[1].split('-');refs=['5'+r for r in refs5]
    lista=int(re.search(r'(?i)precio[^\d]*(\d+)\.000',t)[1]);cj=re.search(r'(?i)CAJA\W*(\d+)\.000',t);cj=int(cj[1]) if cj else 0
    cost=lista-10;Pb=cost+(20 if cost<=65 else 15);promo=cost<=60
    z=psz(re.search(r'Tallas:\s*\(\s*(?i:euro)?\s*([^)]*)\)',t)[1])
    exist=[e for e in D if e['b']=='B5' and set(e['r'])&set(refs)]
    cuadre.append(dict(i=i,refs=refs5,lista=lista,cost=cost,par=Pb,promo=promo,caja=cj,z=z,exist=bool(exist),det=i in DET,t=o['t']))
    if exist:
        for e in exist:setd(e,'11/12');rep.append(e['f'])
        continue
    if i in DET or i not in INF:
        continue
    name,mar,col=INF[i]
    if len(refs5)==2:
        g='DH';f='5%s-D_%s-H.jpg'%tuple(refs5)
        zD=[x for x in z if x<=39];zH=[x for x in z if x>=40];tt=' / '.join(x for x in(tstr(zD),tstr(zH)) if x)
        parts=[]
        if zD:parts.append('5%s-D/%s'%(refs5[0],tstr(zD).lower()))
        if zH:parts.append('5%s-H/%s'%(refs5[1],tstr(zH).lower()))
        lab='  '.join(parts);refl='%s / %s'%tuple(refs);full=all(x in z for x in(36,37,38,39,40,41,42,43,44))
    else:
        g='D' if max(z)<=39 else 'H';code='5'+refs5[0];f='%s-%s.jpg'%(code,g);refs=[code];tt=tstr(z);lab='%s-%s/%s'%(code,g,tt.lower());refl=code
        full=all(x in z for x in((36,37,38,39) if g=='D' else (40,41,42,43,44)))
    if f in byf:f=f.replace('.jpg','_b.jpg')
    assert f not in byf,f
    src='/tmp/fym/p/'+o['f'];im=Image.open(src).convert('RGB');cp='/tmp/b5c/'+o['f'];im.crop((0,0,im.width,im.height-170)).save(cp,quality=95)
    fn='%03d_%s'%(len(caps)+1,f)
    make(cp,lab,SC+fn,1080,1350,0)
    sn,si=slot();e=dict(f=f,b='B5',n=name,r=refs,t=tt,c=col,z=z,g=g,m=mar,s=sn,i=si,u=u,d='11/12')
    if cj:e['x']=1
    make(cp,lab,'p/'+f,640,800,0);new.append(e);byf[f]=e
    cap='*%s* Ref _%s_\n*$%d.000*%s\n*%s*\n~%s~'%(name,refl,Pb,' 🏷️ _Promoción_' if promo else '',tt,col)
    if cj:cap+='\n📦 _$%d.000 por caja_'%cj
    caps.append(dict(f=f,fn=fn,cap=cap,cj=cj,g=g,n=len(refs),lista=lista,ref=refl,full=full,base=cost,par=Pb))
D+=new
TW,TH=420,525
for sn in sorted({e['s'] for e in new}):
    sh=Image.new('RGB',(4*TW,3*TH),'white')
    for d in D:
        if d['s']==sn:
            im=Image.open('p/'+d['f']).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);i=d['i'];sh.paste(im,((i%4)*TW+(TW-im.width)//2,(i//4)*TH+(TH-im.height)//2))
    sh.save('s/%03d.jpg'%sn,quality=66,optimize=True)
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(caps,open('/tmp/w2/caps_b5_1112.json','w'),ensure_ascii=False);json.dump(cuadre,open('/tmp/w2/cuadre_b5_1112.json','w'),ensure_ascii=False)
print('nuevas',len(new),'cajas',sum(1 for c in caps if c['cj']),'completas',sum(1 for c in caps if c['full']),'reposts',len(set(rep)),'cuadre',len(cuadre))
