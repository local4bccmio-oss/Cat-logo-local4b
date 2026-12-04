import re,json,os,sys,datetime as dt
sys.argv=['x']
src=open('/home/claude/cat-logo-local4b/public/updcat_b3b4b5_2211.py').read()
exec(src.split("os.chdir")[0])
os.chdir('/home/claude/cat-logo-local4b/public')
import cv2,numpy as np
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
def brand(n):
    for b in('Louis Vuitton','Alexander McQueen','Golden Goose','Under Armour','Burberry','Hoka','Jordan','Adidas','Nike','New Balance','Bape'):
        if b.lower() in n.lower():return b
    return 'Otras'
INFO={'01123':('Jordan Retro 1 Mid','rosado y beige'),'02835':('Louis Vuitton Trainer','blanco'),'01241':('Jordan Retro 4','negro y morado'),'02826':('Hoka','blanco y negro'),'02830':('Adidas','blanco y lila'),'01136':('Adidas Samba','blanco'),'02822':('Adidas','negro'),'02111':('Adidas','negro'),'02819':('New Balance 9060','negro y gris'),'02820':('New Balance 9060','crema'),'02828':('Adidas','blanco y lila'),'00643':('Jordan Retro 4','negro y blanco'),'02827':('Adidas','azul marino'),'02779':('Jordan Retro 4','gris'),'02786':('Jordan Retro 4','blanco y lila'),'02791':('Jordan Retro 3','negro y gris'),'02128':('Alexander McQueen','negro'),'00413':('Nike SB Dunk Low','azul oscuro y gris'),'01986':('Bape','gris y rojo'),'02805':('Nike Air Force 1','blanco con brillos'),'02807':('New Balance 9060','crema'),'02812':('Louis Vuitton Trainer','negro y blanco'),'02811':('Louis Vuitton Trainer','negro tejido'),'02815':('Louis Vuitton Trainer','vinotinto y blanco'),'02801':('Adidas Superstar','negro'),'01573':('New Balance 530','crema y marrón'),'00180':('Nike','negro'),'02825':('Adidas','gris y naranja'),'02808':('Jordan Retro 4','negro'),'00858':('Louis Vuitton Trainer','negro y blanco'),'01616':('Jordan Retro 3','blanco y plateado'),'02797':('Jordan Retro 4','blanco y negro'),'02824':('Adidas','negro'),'02838':('Louis Vuitton Trainer','negro'),'02809':('Golden Goose','blanco y vinotinto'),'02800':('Golden Goose','negro'),'02149':('Alexander McQueen','blanco y negro'),'02839':('Louis Vuitton Skate','azul marino y blanco'),'01045':('Nike Cortez','gris'),'02802':('Jordan Retro 11 Low','blanco y negro'),'02837':('Jordan Retro 4','blanco y rojo'),'02810':('Jordan Retro 3','blanco y azul claro'),'01361':('Adidas Samba','blanco y animal print'),'01371':('Adidas Samba','negro'),'02780':('Chancla Burberry','negro'),'02782':('Chancla Burberry','negro y blanco'),'02783':('Chancla Burberry','rojo y negro'),'02790':('Chancla Burberry','beige'),'02781':('Chancla Burberry','negro y blanco'),'02850':('Adidas Superstar','negro y plateado'),'01418':('Adidas Superstar','negro y crema')}
def parse_z(raw):
    raw=raw.upper()
    m=re.search(r'(?:HOMBRE|DAMA)\s+(\d\d(?:,\s?\d\d)+)',raw)
    if m and 'DEL' not in raw.split(m[1])[0][-12:]:return [int(x) for x in re.findall(r'\d\d',m[1])]
    z=[]
    for mm_ in re.finditer(r'(DAMA|HOMBRE)\s+DEL\s+(\d+)\s+AL\s+(\d+)',raw):z+=list(range(int(mm_[2]),int(mm_[3])+1))
    if z:return sorted(set(z))
    m=re.search(r'(?:DAMA Y HOMBRE|HOMBRE Y DAMA)\s+DEL\s+(\d+)\s+AL\s+(\d+)',raw)
    if m:return list(range(int(m[1]),int(m[2])+1))
    m=re.search(r'(?:DAMA|HOMBRE)\s+SOLO\s+(?:DEL\s+)?([\d, Y]+)',raw)
    if m:return [int(x) for x in re.findall(r'\d\d',m[1])]
    m=re.search(r'(?:DAMA|HOMBRE)\s+(\d\d)\b',raw)
    if m:return [int(m[1])]
    m=re.search(r'DEL (\d+) AL (\d+)',raw);return list(range(int(m[1]),int(m[2])+1))
rows=json.load(open('/tmp/lc/rows.json'))
def tmin(r):
    d,mo=r['d'].split('/');m=re.match(r'(\d+):(\d+) ([ap])',r['t']);hh=int(m[1])%12+(12 if m[3]=='p' else 0)
    return (int(mo),int(d),hh*60+int(m[2]))
rows.sort(key=tmin)
byref={}
for d in D:
    if d['b']=='B0':
        for q in d['r']:byref.setdefault(q,[]).append(d)
latest={}
for r in rows:latest.setdefault(r['ref'],[]).append(r)
OUT='/tmp/out_b0_0312';os.makedirs(OUT,exist_ok=True);caps=[];new=[];nrep=0;rep=[]
def fixref(r):return '01123' if r['ref']=='01223' else r['ref']
for ref,rs in latest.items():
    last=rs[-1];ex=byref.get(ref)
    z=parse_z(last['raw'])
    raw=last['raw'].upper()
    if ex:
        for e in ex:
            e['z']=z;e['t']=tstr(z);e['d']='3/12';e.pop('a',None);e.pop('h',None)
        nrep+=1;rep.append((ref,last['d'],last['p'],tstr(z)));continue
    ph=[r for r in rs if r['has']]
    if not ph:continue
    rr=ph[0]
    code=fixref(last) if ref=='01223' else ref
    if ref=='02850':z=list(range(36,45));L='DH'
    else:L='DH' if ('DAMA Y HOMBRE' in raw or 'HOMBRE Y DAMA' in raw) else ('H' if 'HOMBRE' in raw else 'D')
    name,col=INFO[code]
    P=last['p']+5
    img=Image.open('/tmp/lc/'+rr['f']).convert('RGB');W,H=img.size
    a=cv2.cvtColor(np.array(img),cv2.COLOR_RGB2BGR);mk=np.zeros(a.shape[:2],np.uint8);mk[0:int(.13*H),int(.66*W):W]=255
    img=Image.fromarray(cv2.cvtColor(cv2.inpaint(a,mk,7,cv2.INPAINT_TELEA),cv2.COLOR_BGR2RGB))
    tmp='/tmp/w2/_t.jpg';img.save(tmp,quality=95)
    t=tstr(z);f='%s-%s.jpg'%(code,L);lab='%s/%s'%(f[:-4],t.lower())
    sn,si=slot();e=dict(f=f,b='B0',n=name,r=[code],t=t,c=col,z=z,g=L,m=brand(name),s=sn,i=si,u=u,d='3/12')
    make(tmp,lab,'p/'+f,640,800,0);new.append(e)
    fn='%02d_%s'%(len(caps)+1,f);make(tmp,lab,OUT+'/'+fn,1080,1350,0)
    caps.append(dict(f=f,fn=fn,ref=code,cap='*%s* Ref _%s_\n*$%d.000*\n*%s*\n~%s~'%(name,code,P,t,col)))
AG=dt.date(2026,11,30);na=0
for d in D+new:
    if d['b']=='B0' and d.get('d') and not d.get('a'):
        dd=d['d'];q=dt.date(2026,int(dd.split('/')[1]),int(dd.split('/')[0]))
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
json.dump(caps,open('/tmp/w2/caps_b0_0312.json','w'),ensure_ascii=False)
print('nuevas',len(new),'reposts',nrep,rep,'agotado',na)
for c in caps:print(c['fn'],'|',c['cap'].replace('\n',' / '))
