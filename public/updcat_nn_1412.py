import re,json,os,sys,shutil
sys.path.insert(0,'/tmp')
from b9pad import cover_nn
from PIL import Image,ImageFilter
os.chdir('/home/claude/cat-logo-local4b/public')
Z='/home/claude/nn1412/'
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
OUT='/home/claude/send_nn_1412';shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT)
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
txt=open(Z+'Chat de WhatsApp con NUEVO NACIONAL.txt',encoding='utf-8').read()
cp=re.findall(r'^14/12/2026,.*?- Oruga: \W*(IMG\S+\.jpg) \(archivo adjunto\)\n((?:(?!\d\d/\d\d/2026).*\n?)*)',txt,re.M)
cp=[(a,' '.join(b.split('\n')[:3]) if False else b.strip()) for a,b in cp]
assert len(cp)==50
REP={2:'9dic_01',3:'18nov_07',6:'9dic_02',8:'6dic_05',9:'9dic_09',10:'9dic_05',11:'9dic_06',13:'6dic_04',14:'6dic_13',17:'6dic_39',19:'9dic_11',20:'9dic_10',23:'6dic_17',25:'10dic_26',27:'10dic_18',28:'9dic_20',29:'9dic_21',30:'9dic_19',31:'23nov_14',32:'9dic_22',41:'6dic_29',45:'24nov_21',46:'24nov_22',49:'23nov_32'}
N={1:('Hugo Boss','Hugo Boss','negro y rojo'),4:('Hugo Boss','Hugo Boss','negro y rojo'),5:('Hugo','Hugo Boss','blanco y rojo'),7:('Hugo','Hugo Boss','negro y rojo'),12:('Hugo Boss','Hugo Boss','negro y blanco'),15:('Hugo Boss','Hugo Boss','negro'),16:('Boss','Hugo Boss','negro y rojo'),18:('Oakley','Oakley','negro'),21:('Oakley','Oakley','negro y blanco'),22:('Karl','Karl','negro'),24:('Karl','Karl','negro'),26:('Coach','Coach','gris oscuro y negro'),33:('Numeris','Numeris','blanco y negro'),34:('Numeris','Numeris','negro y blanco'),35:('Numeris','Numeris','crema y blanco'),36:('Numeris','Numeris','negro charol y blanco'),37:('Christian Louboutin','Christian Louboutin','negro con taches'),38:('Hermes','Hermes','blanco y negro'),39:('Sandalia Louis Vuitton','Louis Vuitton','negro'),40:('Sandalia Dior','Dior','negro'),42:('Sandalia Calvin Klein','Calvin Klein','café'),43:('Sandalia Louis Vuitton','Louis Vuitton','café damero'),44:('Sandalia Calvin Klein','Calvin Klein','blanco y beige'),47:('Sandalia Prada','Prada','negro'),48:('Sandalia Dior','Dior','gris jean')}
def find(p):
    c=[f for f in byf if f.startswith(p+'_')];assert len(c)==1,(p,c);return c[0]
def thumb(src,out,W=640,H=800):
    im=Image.open(src).convert('RGB');bg=im.copy();s=max(W/bg.width,H/bg.height);bg=bg.resize((int(bg.width*s)+1,int(bg.height*s)+1),Image.LANCZOS)
    bg=bg.crop(((bg.width-W)//2,(bg.height-H)//2,(bg.width-W)//2+W,(bg.height-H)//2+H)).filter(ImageFilter.GaussianBlur(W*0.037))
    s=min(W/im.width,H/im.height);fg=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);bg.paste(fg,((W-fg.width)//2,(H-fg.height)//2));bg.save(out,quality=90)
new=[];caps=[];nrep=0;ims={};k2=0
for k,(img,cap) in enumerate(cp,1):
    if k==50:continue
    l1=cap.split('\n')[0].upper()+' '+cap.upper()
    g='DH' if ('HOMBRE Y DAMA' in l1.replace(' y ',' Y ') or 'HOMBRE' in l1 and 'DAMA' in l1) else 'H' if 'HOMBRE' in l1 else 'D'
    lista=int(re.search(r'(\d+)\.000',cap)[1]);venta=lista+10;cost=lista-5
    tula='INCLUYE TULA' in cap.upper();z=[int(x) for x in re.search(r'TALLAS ([\d ]+)',cap)[1].split()];t='%dEUR al %dEUR'%(z[0],z[-1])
    ref='Fr01-'+g;lab='%s/%s'%(ref,t.lower());rep=REP.get(k)
    if rep:
        fn=find(rep);d=byf[fn];nrep+=1;d['d']='14/12';d.pop('a',None);d.pop('h',None);d['r']=[ref];d['t']=t;d['g']=g;d['z']=z;col=d['c'];n=d['n']
    else:
        n,m,col=N[k];fn='14dic_%02d_%s.jpg'%(k,ref);sn,si=slot()
        d=dict(f=fn,b='NN',n=n,r=[ref],t=t,c=col,z=z,g=g,m=m,s=sn,i=si,u=u,d='14/12');new.append(d);byf[fn]=d
    path='%s/%02d_%s'%(OUT,k,fn);cover_nn(Z+img,lab,path)
    thumb(path,'p/'+fn)
    if not rep:ims.setdefault(d['s'],{})[d['i']]=Image.open('p/'+fn)
    c='*%s* Ref _%s_\n*$%d.000*\n*%s*\n~%s~'%(n,ref,venta,t,col)+('\n🎒 _incluye tula_' if tula else '')
    caps.append(dict(k=k,f=fn,fn=os.path.basename(path),cap=c,lista=lista,costo=cost,venta=venta,repost=bool(rep)))
TW,TH=420,525
for sn,mp in ims.items():
    p='s/%03d.jpg'%sn
    sh=Image.open(p).convert('RGB') if os.path.exists(p) else Image.new('RGB',(4*TW,3*TH),'white')
    for i,im in mp.items():
        t_=im.copy();t_.thumbnail((TW,TH),Image.LANCZOS);sh.paste(t_,((i%4)*TW+(TW-t_.width)//2,(i//4)*TH+(TH-t_.height)//2))
    sh.save(p,quality=66,optimize=True)
D+=new
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(caps,open('/tmp/caps_nn_1412.json','w'),ensure_ascii=False)
print('nuevas',len(new),'reposts',nrep)
for c in caps:print(c['k'],c['fn'],'|',c['cap'].replace('\n',' / '),'|costo',c['costo'])
