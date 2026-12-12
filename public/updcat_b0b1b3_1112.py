import re,json,os,sys,shutil
sys.path.insert(0,'/tmp')
from b9pad import cover3,cover_nn
from b9cover import pill
from PIL import Image,ImageFilter
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1])
def tstr(z):
    out=[];run=[]
    for n in z:
        if run and n==run[-1]+1:run.append(n)
        else:
            if run:out.append(run)
            run=[n]
    if run:out.append(run)
    return ' / '.join(('%dEUR'%r[0]) if len(r)==1 else ('%dEUR-%dEUR'%(r[0],r[1]) if len(r)==2 else '%dEUR al %dEUR'%(r[0],r[-1])) for r in out)
def complete(g,s):
    s=set(s);D_={36,37,38,39}<=s;H_={40,41,42,43,44}<=s
    return {'D':D_,'H':H_,'DH':D_ and H_,'N':set(range(28,36))<=s}[g]
def pub(c):return c+20 if c<=65 else c+15
def thumb(src,out,W=640,H=800):
    im=Image.open(src).convert('RGB');bg=im.copy();s=max(W/bg.width,H/bg.height);bg=bg.resize((int(bg.width*s)+1,int(bg.height*s)+1),Image.LANCZOS)
    bg=bg.crop(((bg.width-W)//2,(bg.height-H)//2,(bg.width-W)//2+W,(bg.height-H)//2+H)).filter(ImageFilter.GaussianBlur(W*0.037))
    s=min(W/im.width,H/im.height);fg=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);bg.paste(fg,((W-fg.width)//2,(H-fg.height)//2));bg.save(out,quality=90)
INFO={ # code:(nombre,marca,color)
'02183':('Nike Air Force 1 Supreme','Nike','negro'),'02872':('New Balance 9060','New Balance','gris plateado'),'02874':('New Balance 530','New Balance','blanco y rosado'),
'02870':('New Balance','New Balance','blanco y gris'),'02044':('Air Jordan 3','Jordan','blanco y verde'),'02876':('Golden Goose','Golden Goose','blanco y gris'),
'01057':('Puma','Puma','gris y verde menta'),'01099':('Nike Dunk','Nike','negro y blanco'),'02879':('Golden Goose','Golden Goose','blanco y morado'),
'02878':('Air Jordan 3','Jordan','azul jean y blanco'),'02877':('Air Jordan 3','Jordan','crema y café'),'02880':('Nike SB Dunk','Nike','gris y negro'),
'01327':('Nike Cortez','Nike','blanco y verde'),'02887':('Adidas Adizero','Adidas','blanco y azul claro'),'02886':('Nike Dunk Low','Nike','azul y blanco'),
'02881':('Air Jordan 1 Mid','Jordan','negro y gris'),'00651':('Nike Air Force 1','Nike','rosado'),'00487':('New Balance 530','New Balance','blanco y azul oscuro'),
'02882':('Nike Air Force 1 Supreme','Nike','gris'),'02885':('Air Jordan 4','Jordan','café y verde militar'),'02888':('Adidas Superstar','Adidas','blanco y negro'),
'02891':('Golden Goose','Golden Goose','blanco y gris'),'02890':('Air Jordan 3','Jordan','gris y blanco'),'02844':('Adidas Samba','Adidas','blanco y goma'),
'02804':('Louis Vuitton Trainer','Louis Vuitton','beige y blanco'),'02857':('New Balance 9060','New Balance','negro y gris'),'02858':('New Balance 9060','New Balance','crema y gris'),
'02840':('New Balance 9060','New Balance','crema y verde'),'02777':('Chancla Nike','Nike','negro y blanco'),'02749':('Chancla Burberry','Burberry','café oscuro'),
'01184':('Puma','Puma','crema verde y goma'),'02451':('On Cloud','On Cloud','gris y blanco'),'02511':('On Cloud','On Cloud','blanco y rosado'),'02093':('Off White Air Jordan 1','Off White','blanco'),
'11423':('New Balance 9060','New Balance','blanco y gris'),'15055':('Air Jordan 1 Low','Jordan','negro y rosado'),'15056':('Nike Court','Nike','blanco'),
'15057':('Adidas Samba','Adidas','café y blanco'),'15058':('Air Jordan 1 Low','Jordan','crema blanco y rosado'),'13091':('Nike Air Max Plus 3','Nike','blanco rojo y gris'),
'15059':('Nike Air Max Plus 3','Nike','negro y rojo'),'14151':('Nike Air Max Plus 3','Nike','negro'),'15060':('Nike Air Max Plus 3','Nike','negro y blanco'),
'15061':('Nike Air Max Plus 3','Nike','blanco y azul oscuro'),'134':('Alexander McQueen','Otras','negro y blanco'),'15080':('Air Jordan','Jordan','blanco rojo y negro'),
'15073':('Nike Dunk Low','Nike','topo y blanco'),'14640':('Nike SB Dunk Low','Nike','azul y blanco'),'15081':('Air Jordan Max Aura','Jordan','blanco y negro'),
'15071':('Adidas Superstar','Adidas','rosado claro'),'15072':('Adidas Superstar','Adidas','azul claro'),'15082':('Nike Dunk Low','Nike','café oscuro y blanco'),
'15079':('Air Jordan Max Aura','Jordan','blanco y negro'),'33137':('Adidas Adizero Prime','Adidas','blanco y turquesa'),'33136':('Adidas Adizero Prime','Adidas','blanco y lila'),'33135':('Adidas Adizero Prime','Adidas','blanco y azul claro')}
items=json.load(open('/tmp/w3/items.json'))
for it in items:
    if it['code']=='02093':it['z']=[41,44]
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
OUT='/home/claude/s12';shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT);os.makedirs('/tmp/w3/src',exist_ok=True)
byf={d['f']:d for d in D};byc={}
for d in D:byc.setdefault((d['b'],d['f'].split('-')[0]),[]).append(d)
new=[];caps=[];rep=[];cuadre=[]
for it in items:
    b=it['b'];code=it['code'];L=it['L']
    cost=L if b=='B1' else L-10
    cb=it.get('cb') if b=='B1' else None
    if cb is not None and cb>L:cb=None
    cuadre.append(dict(b=b,code=code,g=it['g'],chat=L,cost=cost,caja=cb))
    if it['exists']:
        for e in byc[(b,code)]:
            e['d']='11/12';e.pop('h',None)
            if len(e['z'])>3:e.pop('a',None)
            if b=='B1' and cb:e['x']=1
        rep.append(code);continue
    name,mk,col=INFO[code];g=it['g'];z=it['z'];t=tstr(z)
    f='%s-%s.jpg'%(code,g);lab='%s/%s'%(f[:-4],t.lower())
    src='/tmp/w3/src/%s.jpg'%code;im=Image.open(it['img']).convert('RGB');im.thumbnail((1280,1600),Image.LANCZOS);im.save(src,quality=92)
    full=complete(g,z)
    path='%s/%03d_%s'%(OUT,len(caps)+1,f)
    mode='cover3' if (b!='B1' and pill(im) is not None) else 'nn'
    (cover3 if mode=='cover3' else cover_nn)(src,lab,path)
    thumb(path,'p/'+f)
    sn,si=slot()
    e=dict(f=f,b=b,n=name,r=[code+('_' if b=='B1' else '')],t=t,c=col,z=z,g=g,m=mk,s=sn,i=si,u=u,d='11/12')
    if len(z)<=3 or not full:e['a']=1
    if cb:e['x']=1
    new.append(e)
    P=pub(cost);prom=cost<=60
    cap='*%s* Ref _%s_\n*$%d.000*%s\n*%s*\n~%s~'%(name,code,P,' 🏷️ _Promoción_' if prom else '',t,col)
    if cb:cap+='\n📦 _$%d.000 por caja_'%(cb+5)
    caps.append(dict(f=f,fn=os.path.basename(path),b=b,cap=cap,full=full,cb=(cb+5) if cb else 0,g=g,par=P,cost=cost,mode=mode))
D+=new
TW,TH=420,525
for sn in sorted({e['s'] for e in new}):
    sh=Image.new('RGB',(4*TW,3*TH),'white')
    for d in D:
        if d['s']==sn:
            im=Image.open('p/'+d['f']).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);i=d['i'];sh.paste(im,((i%4)*TW+(TW-im.width)//2,(i//4)*TH+(TH-im.height)//2))
    sh.save('s/%03d.jpg'%sn,quality=66,optimize=True)
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(caps,open('/tmp/w3/caps.json','w'),ensure_ascii=False);json.dump(cuadre,open('/tmp/w3/cuadre.json','w'),ensure_ascii=False)
print('nuevas',len(new),'repost',len(rep),'completas',sum(c['full'] for c in caps),'cajas',sum(1 for c in caps if c['cb'] and c['full']))
print([ (c['f'],c['mode']) for c in caps if c['mode']=='nn' and c['b']!='B1'])
