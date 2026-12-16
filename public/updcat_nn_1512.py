import re,json,os,sys,shutil
sys.path.insert(0,'/tmp')
from b9pad import cover_nn
from PIL import Image,ImageFilter
os.chdir('/home/claude/cat-logo-local4b/public')
Z='/home/claude/znn/'
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
OUT='/home/claude/send_nn_1512';shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT)
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
txt=open(Z+'Chat de WhatsApp con NUEVO NACIONAL.txt',encoding='utf-8').read()
cp=re.findall(r'^15/12/2026,.*?- Oruga: \W*(IMG\S+\.jpg) \(archivo adjunto\)\n((?:(?!\d\d/\d\d/2026).*\n?)*)',txt,re.M)
cp=[(a,' '.join(b.split('\n')[:3]) if False else b.strip()) for a,b in cp]
assert len(cp)==40
REP={3:'6dic_01',4:'14dic_04',5:'9dic_05',6:'9dic_09',7:'6dic_12',8:'10dic_09',11:'6dic_13',13:'10dic_03',16:'14dic_34',17:'14dic_36',18:'22nov_23',20:'9dic_22',21:'4nov_39',22:'11nov_17',23:'10dic_21',24:'6dic_19',25:'6dic_21',27:'9dic_16',28:'14dic_47',29:'4nov_29',30:'4nov_31',31:'12nov_11',32:'9dic_27',33:'9dic_28',34:'24nov_21',35:'23nov_33',36:'23nov_34',37:'6dic_39',38:'23nov_36',39:'23nov_37',40:'24nov_22'}
N={1:('Gucci','Gucci','negro con logo GG'),2:('Prada','Prada','negro charol'),9:('Clemont','Clemont','negro y rojo'),10:('Clemont','Clemont','negro'),12:('Hugo Boss','Hugo Boss','blanco y gris'),14:('Christian Louboutin','Christian Louboutin','negro con taches'),15:('Gucci','Gucci','negro con logo GG'),19:('Gucci','Gucci','beige GG y blanco'),26:('Gucci','Gucci','gris GG con cordones crema')}
def find(p):
    c=[f for f in byf if f.startswith(p+'_')];assert len(c)==1,(p,c);return c[0]
def thumb(src,out,W=640,H=800):
    im=Image.open(src).convert('RGB');bg=im.copy();s=max(W/bg.width,H/bg.height);bg=bg.resize((int(bg.width*s)+1,int(bg.height*s)+1),Image.LANCZOS)
    bg=bg.crop(((bg.width-W)//2,(bg.height-H)//2,(bg.width-W)//2+W,(bg.height-H)//2+H)).filter(ImageFilter.GaussianBlur(W*0.037))
    s=min(W/im.width,H/im.height);fg=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);bg.paste(fg,((W-fg.width)//2,(H-fg.height)//2));bg.save(out,quality=90)
new=[];caps=[];nrep=0;ims={};k2=0
for k,(img,cap) in enumerate(cp,1):
    l1=cap.split('\n')[0].upper()+' '+cap.upper()
    g='DH' if ('HOMBRE Y DAMA' in l1.replace(' y ',' Y ') or 'HOMBRE' in l1 and 'DAMA' in l1) else 'H' if 'HOMBRE' in l1 else 'D'
    lista=int(re.search(r'(\d+)\.000',cap)[1]);venta=lista+10;cost=lista-5
    tula='INCLUYE TULA' in cap.upper();z=[int(x) for x in re.search(r'TALLAS ([\d ]+)',cap)[1].split()];t='%dEUR al %dEUR'%(z[0],z[-1])
    ref='Fr01-'+g;lab='%s/%s'%(ref,t.lower());rep=REP.get(k)
    if rep:
        fn=find(rep);d=byf[fn];nrep+=1;d['d']='15/12';d.pop('a',None);d.pop('h',None);d['r']=[ref];d['t']=t;d['g']=g;d['z']=z;col=d['c'];n=d['n']
    else:
        n,m,col=N[k];fn='15dic_%02d_%s.jpg'%(k,ref);sn,si=slot()
        d=dict(f=fn,b='NN',n=n,r=[ref],t=t,c=col,z=z,g=g,m=m,s=sn,i=si,u=u,d='15/12');new.append(d);byf[fn]=d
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
json.dump(caps,open('/tmp/caps_nn_1512.json','w'),ensure_ascii=False)
print('nuevas',len(new),'reposts',nrep)
for c in caps:print(c['k'],c['fn'],'|',c['cap'].replace('\n',' / '),'|costo',c['costo'])
