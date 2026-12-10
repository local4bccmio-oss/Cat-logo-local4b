import re,json,os,sys,shutil
sys.path.insert(0,'/tmp')
from b9pad import cover_nn
from PIL import Image,ImageFilter
os.chdir('/home/claude/cat-logo-local4b/public')
Z='/tmp/z_NUEVO_NACIONAL_9/'
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
OUT='/home/claude/send_nn_9dic';shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT)
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
txt=open(Z+'Chat de WhatsApp con NUEVO NACIONAL.txt',encoding='utf-8').read()
cp=re.findall(r'^9/12/2026, .*? - Oruga: ‎(IMG-\d+-WA\d+\.jpg) \(archivo adjunto\)\n(.*)',txt,re.M)
# (nombre, marca, color, repost_f)
T=[('Hugo Boss','Hugo Boss','negro y rojo',0),('Hugo Boss','Hugo Boss','negro y blanco',0),('Karl','Karl','negro charol',0),('Hugo Boss','Hugo Boss','blanco y negro',0),('Hugo Boss','Hugo Boss','blanco y rojo',0),('Hugo Boss','Hugo Boss','negro y rojo',0),('Hugo Boss','Hugo Boss','negro charol',0),
('Hugo Boss','Hugo Boss',None,'6dic_13_Fr01-H.jpg'),('Hugo Boss','Hugo Boss','negro y rojo',0),('Oakley','Oakley','negro y rojo',0),('Oakley','Oakley','blanco y negro',0),('Clemont','Clemont','negro',0),('Karl','Karl','blanco',0),('Karl','Karl','negro y dorado',0),('Karl','Karl','negro',0),
('Adidas Campus','Adidas','beige',0),('Adidas Campus','Adidas','azul claro',0),('Adidas Campus','Adidas',None,'4nov_39_Fr01-D.jpg'),('Gucci','Gucci','celeste y blanco',0),('Gucci','Gucci','azul y blanco',0),('Gucci','Gucci','negro',0),('Gucci','Gucci','gris azulado y blanco',0),('Gucci','Gucci','gris azul y blanco',0),('Gucci','Gucci','café y blanco',0),
('Gucci','Gucci',None,'18nov_14_Fr01-D.jpg'),('Gucci','Gucci','blanco y gris',0),('UGG','UGG','beige',0),('UGG','UGG','negro',0),('Sandalia Gucci','Gucci',None,'24nov_21_Fr01-D.jpg'),('Sandalia Gucci','Gucci',None,'24nov_22_Fr01-D.jpg'),('Gucci','Gucci','azul y verde',0),('Coach','Coach',None,'23nov_06_Fr01-DH.jpg')]
assert len(T)==len(cp)==32
def tstr(g):return '36EUR al 39EUR' if g=='D' else '40EUR al 44EUR'
def thumb(src,out,W=640,H=800):
    im=Image.open(src).convert('RGB');bg=im.copy();s=max(W/bg.width,H/bg.height);bg=bg.resize((int(bg.width*s)+1,int(bg.height*s)+1),Image.LANCZOS)
    bg=bg.crop(((bg.width-W)//2,(bg.height-H)//2,(bg.width-W)//2+W,(bg.height-H)//2+H)).filter(ImageFilter.GaussianBlur(W*0.037))
    s=min(W/im.width,H/im.height);fg=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);bg.paste(fg,((W-fg.width)//2,(H-fg.height)//2));bg.save(out,quality=90)
new=[];caps=[];nrep=0;ims={}
for k,((img,cap),(n,m,col,rep)) in enumerate(zip(cp,T),1):
    l1=cap.split('\n')[0].upper();g='H' if 'HOMBRE' in l1 else 'D'
    lista=int(re.search(r'\$(\d+)\.000',cap)[1]);venta=lista+10;cost=lista-5
    tula='INCLUYE TULA' in cap.upper();t=tstr(g);z=[36,37,38,39] if g=='D' else [40,41,42,43,44]
    ref='Fr01-'+g;lab='%s/%s'%(ref,t.lower())
    if rep:
        d=byf[rep];nrep+=1;d['d']='9/12';d.pop('a',None);d.pop('h',None);col=d['c'];fn=rep
    else:
        fn='9dic_%02d_%s.jpg'%(k,ref);sn,si=slot()
        d=dict(f=fn,b='NN',n=n,r=[ref],t=t,c=col,z=z,g=g,m=m,s=sn,i=si,u=u,d='9/12');new.append(d);byf[fn]=d
    path='%s/%02d_%s'%(OUT,k,fn);cover_nn(Z+img,lab,path)
    thumb(path,'p/'+fn)
    if not rep:ims.setdefault(d['s'],{})[d['i']]=Image.open('p/'+fn)
    c='*%s* Ref _%s_\n*$%d.000*\n*%s*\n~%s~'%(n,ref,venta,t,col)+('\n🎒 _incluye tula_' if tula else '')
    caps.append(dict(f=fn,fn=os.path.basename(path),cap=c,lista=lista,costo=cost,venta=venta,img=img,repost=bool(rep)))
TW,TH=420,525
for sn,mp in ims.items():
    p='s/%03d.jpg'%sn
    sh=Image.open(p).convert('RGB') if os.path.exists(p) else Image.new('RGB',(4*TW,3*TH),'white')
    for i,im in mp.items():
        t_=im.copy();t_.thumbnail((TW,TH),Image.LANCZOS);sh.paste(t_,((i%4)*TW+(TW-t_.width)//2,(i//4)*TH+(TH-t_.height)//2))
    sh.save(p,quality=66,optimize=True)
D+=new
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(caps,open('/tmp/caps_nn_0912.json','w'),ensure_ascii=False)
print('nuevas',len(new),'reposts',nrep)
for c in caps:print(c['fn'],'|',c['cap'].replace('\n',' / '))
