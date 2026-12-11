import re,json,os,sys,shutil
sys.path.insert(0,'/tmp')
from b9pad import cover_nn
from PIL import Image,ImageFilter
os.chdir('/home/claude/cat-logo-local4b/public')
Z='/tmp/nn2/'
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
OUT='/home/claude/send_nn_1012';shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT)
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
txt=open(Z+'Chat de WhatsApp con NUEVO NACIONAL.txt',encoding='utf-8').read()
cp=re.findall(r'^10/12/2026, .*? - Oruga: ‎(IMG-\d+-WA\d+\.jpg) \(archivo adjunto\)\n(.*)',txt,re.M)
# (nombre, marca, color, repost_f)
R={1:'18nov_16_Fr01-DH.jpg',4:'9dic_01_Fr01-H.jpg',5:'9dic_02_Fr01-H.jpg',6:'9dic_03_Fr01-H.jpg',7:'9dic_10_Fr01-H.jpg',8:'9dic_11_Fr01-H.jpg',10:'9dic_07_Fr01-H.jpg',11:'6dic_13_Fr01-H.jpg',12:'6dic_01_Fr01-H.jpg',13:'6dic_02_Fr01-H.jpg',19:'9dic_17_Fr01-D.jpg',22:'4nov_39_Fr01-D.jpg',25:'11nov_24_Fr01-D.jpg',28:'18nov_02_Fr01-DH.jpg'}
N={2:('Louis Vuitton','Louis Vuitton','negro'),3:('Karl','Karl','negro'),9:('Karl','Karl','negro charol'),14:('Christian Louboutin','Christian Louboutin','negro con taches'),15:('Gucci','Gucci','gris y azul oscuro'),16:('Gucci','Gucci','plateado y gris'),17:('Coach','Coach','negro'),18:('Calvin Klein','Calvin Klein','negro'),20:('Adidas Campus','Adidas','beige'),21:('Adidas Campus','Adidas','café'),23:('Naked','Naked','negro'),24:('Gucci','Gucci','café y beige'),26:('Karl','Karl','dorado'),27:('Numeris','Numeris','negro y blanco')}
T=[]
for k in range(1,29):
    if k in R:T.append((None,None,None,R[k]))
    else:T.append(N[k]+(0,))
assert len(T)==len(cp)==28
def tstr(g):return '36EUR al 39EUR' if g=='D' else '40EUR al 44EUR'
def thumb(src,out,W=640,H=800):
    im=Image.open(src).convert('RGB');bg=im.copy();s=max(W/bg.width,H/bg.height);bg=bg.resize((int(bg.width*s)+1,int(bg.height*s)+1),Image.LANCZOS)
    bg=bg.crop(((bg.width-W)//2,(bg.height-H)//2,(bg.width-W)//2+W,(bg.height-H)//2+H)).filter(ImageFilter.GaussianBlur(W*0.037))
    s=min(W/im.width,H/im.height);fg=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);bg.paste(fg,((W-fg.width)//2,(H-fg.height)//2));bg.save(out,quality=90)
new=[];caps=[];nrep=0;ims={}
for k,((img,cap),(n,m,col,rep)) in enumerate(zip(cp,T),1):
    l1=cap.split('\n')[0].upper();g='H' if 'HOMBRE' in l1 else 'D'
    lista=int(re.search(r'\$(\d+)\.000',cap)[1]);venta=lista+10;cost=lista-5
    tula='INCLUYE TULA' in cap.upper();z=[int(x) for x in re.search(r'TALLAS ([\d ]+)',cap)[1].split()];t='%dEUR al %dEUR'%(z[0],z[-1])
    ref='Fr01-'+g;lab='%s/%s'%(ref,t.lower())
    if rep:
        d=byf[rep];nrep+=1;d['d']='10/12';d.pop('a',None);d.pop('h',None);d['r']=[ref];d['t']=t;d['g']=g;d['z']=z;col=d['c'];fn=rep;n=d['n']
    else:
        fn='10dic_%02d_%s.jpg'%(k,ref);sn,si=slot()
        d=dict(f=fn,b='NN',n=n,r=[ref],t=t,c=col,z=z,g=g,m=m,s=sn,i=si,u=u,d='10/12');new.append(d);byf[fn]=d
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
json.dump(caps,open('/tmp/caps_nn_1012.json','w'),ensure_ascii=False)
print('nuevas',len(new),'reposts',nrep)
for c in caps:print(c['fn'],'|',c['cap'].replace('\n',' / '))
