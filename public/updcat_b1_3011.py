import re,json,os,datetime as dt
from PIL import Image,ImageDraw,ImageFont
exec(open('updcat_b3b4b5_2211.py').read().split("os.chdir")[0].split("def pub")[0])
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
INFO={'2124':('Nike P-6000','plateado y blanco','Nike'),'5008':('Adidas F50 guayo','blanco y azul','Adidas'),'5009':('Adidas F50 guayo','rojo, azul y blanco','Adidas'),'305':('Adidas Samba','blanco','Adidas'),'2925':('Adidas Samba','crema y negro','Adidas'),'120':('Adidas Samba plataforma','blanco y negro','Adidas'),'5018':('Golden Goose Super-Star','blanco y negro','Golden Goose'),'5020':('Hoka Bondi 8','gris y amarillo','Hoka'),'5021':('Hoka Bondi 8','azul y rosado','Hoka'),'885':('Alexander McQueen','blanco','Alexander McQueen'),'886':('Alexander McQueen','blanco','Alexander McQueen'),'887':('Alexander McQueen','negro','Alexander McQueen'),'4804':('Under Armour bota','café','Under Armour'),'5024':('Vans Knu Skool','gris y crema','Vans')}
FIXR={'1847':('Nike SB Dunk Low','negro y blanco'),'4139':('Adidas Advantage','blanco'),'1609':('Adidas','blanco y beige'),'4518':('Air Jordan 3','azul jean y blanco'),'3989':('Puma','blanco'),'4803':('Under Armour bota','negro y gris camuflado')}
rows=json.load(open('/tmp/w/rows_b1_3011.json'))
OA='/mnt/user-data/uploads/n30c';os.makedirs(OA,exist_ok=True);new=[];caps=[]
for k,r in enumerate(rows,1):
    ref=r['ref'];g=r['g'];code='1'+ref;L=r['p'];cb=r['cb'];par=L+(20 if L<=65 else 15);f='%s-%s.jpg'%(code,g);src='/tmp/b1n4/'+r['f']
    if f in byf:
        d=byf[f];d['d']=r['day']+'/11';d.pop('a',None);d.pop('h',None);d['x']=1
        if ref in FIXR:d['n'],d['c']=FIXR[ref]
        n,c,t=d['n'],d['c'],d['t']
    else:
        n,c,m=INFO[ref];z={'D':[36,37,38,39],'N':list(range(28,36))}.get(g,[40,41,42,43,44]);t=tstr(z);sn,si=slot()
        d=dict(f=f,b='B1',n=n,r=[code],t=t,c=c,z=z,g=g,m=m,s=sn,i=si,u=u,d=r['day']+'/11',x=1)
        make(src,'%s-%s/%s'%(code,g,t.lower()),'p/'+f,640,800,0);new.append(d);byf[f]=d
    make(src,'%s-%s/%s'%(code,g,t.lower()),OA+'/%02d_%s'%(k,f),1080,1350,0)
    cap='*%s* Ref _%s_\n*$%d.000*\n*%s*\n~%s~\n📦 _$%d.000 por caja_'%(n,code,par,t,c,cb+5)
    caps.append(dict(f=f,fn='%02d_%s'%(k,f),cap=cap,caja=cb+5,gen={'D':'dama','N':'niño'}.get(g,'hombre')))
D+=new
TW,TH=420,525
for sn in sorted({e['s'] for e in new}):
    sh=Image.new('RGB',(4*TW,3*TH),'white')
    for d in D:
        if d['s']==sn:
            im=Image.open('p/'+d['f']).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);i=d['i'];sh.paste(im,((i%4)*TW+(TW-im.width)//2,(i//4)*TH+(TH-im.height)//2))
    sh.save('s/%03d.jpg'%sn,quality=66,optimize=True)
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(caps,open('/tmp/w/caps_b1_3011.json','w'),ensure_ascii=False)
print('nuevas',len(new))
for c in caps:print(c['fn'],'|',c['cap'].replace('\n',' / '))
