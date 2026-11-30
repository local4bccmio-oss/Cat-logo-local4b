import re,json,os,sys,datetime as dt
exec(open('updcat_b3b4b5_2211.py').read().split("os.chdir")[0])
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
def brand(n):
    for b in('Louis Vuitton','Under Armour','Converse','Vans','Skechers','Burberry','The North Face','On Cloud','Jordan','Adidas','Nike','Puma','New Balance'):
        if b.lower() in n.lower():return b
    return 'Otras'
CS='Chancla Skechers';CN='Chancla Nike';CB='Chancla Burberry'
CN='Chancla Nike';CSB='Chancla Nike SB';PU='Bailarina Puma';LV='Louis Vuitton Trainer'
INFO={'00014':('Nike Total 90','azul y dorado'),'00020':('Nike Total 90','rojo y blanco'),'00008':('Nike Total 90','negro'),'00019':('Nike Total 90','blanco y dorado'),'00012':('Nike Total 90','plateado y rojo'),'00319':('Nike Total 90','blanco y negro'),'00111':('Nike Total 90','negro y plateado'),'00270':('Nike Total 90','azul rey'),'00009':('Nike Total 90','dorado y rojo'),'01103':('Puma Ultra','celeste y blanco'),'01208':('Nike Mercurial','multicolor'),'01705':('Nike Mercurial','morado'),'01710':('Adidas Predator Bape','camuflado y dorado'),'01714':('Puma Ultra Bape','camuflado multicolor'),'01875':('Asics Gel Kayano','rosado'),'02522':('Puma Palermo','negro y blanco'),'01240':('Puma Suede','blanco y gris'),'02532':('Puma Suede','gris'),'02527':('Puma Suede','negro y rojo'),'02570':('Louis Vuitton Trainer','azul marino y blanco'),'02550':('Louis Vuitton Trainer','beige monograma')}
rows=json.load(open('/tmp/w/rows_b0_3011b.json'));seen=set();R2=[]
for x in rows:
    if x['ref'] in seen:continue
    seen.add(x['ref']);R2.append(x)
rows=R2
byref={}
for d in D:
    if d['b']=='B0':
        for q in d['r']:byref.setdefault(q,[]).append(d)
def parse_z(raw):
    raw=raw.upper()
    m=re.search(r' (\d\d(?:,\d\d)+) ',raw)
    if m and 'DEL' not in raw:return [int(x) for x in m[1].split(',')]
    if 'HOMBRE Y DAMA' in raw:
        m=re.search(r'DEL (\d+) AL (\d+)',raw);return list(range(int(m[1]),int(m[2])+1))
    m=re.search(r'SOLO ([\d, ]+)',raw)
    if m:return [int(x) for x in re.findall(r'\d+',m[1])]
    if 'DAMA 36,39 Y HOMBRE' in raw:
        m=re.search(r'DEL (\d+) AL (\d+)',raw);return [36,37,38,39]+list(range(int(m[1]),int(m[2])+1))
    m=re.search(r'DEL (\d+) AL (\d+)',raw);return list(range(int(m[1]),int(m[2])+1))
OUT='/mnt/user-data/uploads/n30k';os.makedirs(OUT,exist_ok=True);caps=[];new=[];nrep=0
import cv2,numpy as np
for r in rows:
    ref=r['ref'];raw=r['raw'].upper();z=parse_z(raw)
    L='N' if 'NIÑO' in raw else ('DH' if 'HOMBRE Y DAMA' in raw else ('H' if 'HOMBRE' in raw else 'D'))
    ex=byref.get(ref,[])
    P=r['p']+5
    src_='/tmp/w/zc/'+r['f']
    im=Image.open(src_).convert('RGB');W,H=im.size
    a=cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR);mk=np.zeros(a.shape[:2],np.uint8);mk[0:int(.13*H),int(.66*W):W]=255
    im=Image.fromarray(cv2.cvtColor(cv2.inpaint(a,mk,7,cv2.INPAINT_TELEA),cv2.COLOR_BGR2RGB))
    tmp='/tmp/w/_t.jpg';im.save(tmp,quality=95)
    if ex:
        e=ex[0];f=e['f'];t=tstr(z);e['z']=z;e['t']=t;e['d']=r['d'];e.pop('a',None);e.pop('h',None);nrep+=1
        lab='%s/%s'%(f[:-4],t.lower());make(tmp,lab,'p/'+f,640,800,0)
        if len(ex)>1:
            for e2 in ex[1:]:e2['d']=r['d'];e2.pop('a',None);e2.pop('h',None)
    else:
        name,col=INFO[ref];t=tstr(z);f='%s-%s.jpg'%(ref,L);lab='%s/%s'%(f[:-4],t.lower())
        sn,si=slot();e=dict(f=f,b='B0',n=name,r=[ref],t=t,c=col,z=z,g=L,m=brand(name),s=sn,i=si,u=u,d=r['d'])
        make(tmp,lab,'p/'+f,640,800,0);new.append(e);byf[f]=e
        fn='%02d_%s'%(len(caps)+1,f);make(tmp,lab,OUT+'/'+fn,1080,1350,0)
        caps.append(dict(f=f,fn=fn,cap='*%s* Ref _%s_\n*$%d.000*\n*%s*\n~%s~'%(name,ref,P,t,col)))
AG=dt.date(2026,11,20);na=0
for d in D+new:
    if d['b']=='B0' and d.get('d') and not d.get('a'):
        q=dt.date(2026,int(d['d'][3:5]),int(d['d'][:2]))
        if q<=AG or len(d['z'])<=3:d['a']=1;na+=1
D+=new
TW,TH=420,525
for sn in sorted({e['s'] for e in new}):
    sh=Image.new('RGB',(4*TW,3*TH),'white')
    for d in D:
        if d['s']==sn:
            im=Image.open('p/'+d['f']).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);i=d['i'];sh.paste(im,((i%4)*TW+(TW-im.width)//2,(i//4)*TH+(TH-im.height)//2))
    sh.save('s/%03d.jpg'%sn,quality=66,optimize=True)
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(caps,open('/tmp/w/caps_b0_3011b.json','w'),ensure_ascii=False)
print('nuevas',len(new),'reposts',nrep,'caps',len(caps),'agotado',na)
for c in caps:print(c['fn'],'|',c['cap'].replace('\n',' / '))
