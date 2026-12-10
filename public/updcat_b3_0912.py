import re,json,os,sys,shutil,glob
sys.path.insert(0,'/tmp');sys.path.insert(0,'/tmp/det')
from b9pad import cover3,cover_nn
from b9cover import pill
from PIL import Image,ImageFilter
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
OUT='/home/claude/send_b3_9dic';shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT);os.makedirs('/tmp/b3src',exist_ok=True)
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
INFO={'3106':('Hermes','negro y naranja'),'3104':('Hermes','verde militar y blanco'),'3122':('Hermes','negro'),'3120':('Hermes','negro y blanco'),'3121':('Hermes','gris blanco y negro'),
'3093':('Armani Exchange','negro'),'3089':('Armani Exchange','negro y goma'),'3112':('Armani Exchange','negro y blanco'),'3115':('Armani Exchange','blanco crema'),'3117':('Armani Exchange','negro y goma'),
'3119':('Armani Exchange','gris oscuro y blanco'),'3126':('Armani Exchange','negro y goma'),'3118':('Armani Exchange','blanco'),'3114':('Armani Exchange','gris y negro'),'3116':('Armani Exchange','negro y gris claro'),'3113':('Armani Exchange','gris y negro'),
'3127':('Lacoste Partner','blanco y azul'),'3129':('Lacoste Partner','negro y café'),'3128':('Lacoste Partner','negro y blanco'),'3130':('Lacoste Partner','blanco azul y rojo'),'2437':('Puma California','gris y blanco'),
'3132':('Sandalia Adidas Kids','negro'),'3133':('Sandalia Adidas Kids','gris naranja y azul'),'3131':('Sandalia Adidas Kids','rosado'),'3123':('Off White Kids','negro y gris'),'3124':('Off White Kids','gris y blanco'),'3125':('Off White Kids','gris plateado'),'3134':('Adidas Samba Kids','blanco rojo y goma'),
'3099':('Skechers Glide Step','blanco y crema'),'3110':('Skechers Glide Step','azul claro'),'3095':('Skechers Glide Step','negro'),'3103':('Skechers Glide Step','negro y blanco'),
'3094':('Skechers Glide-Ins','blanco y gris'),'3107':('Skechers Glide-Ins','negro'),'3108':('Skechers Glide-Ins','negro y blanco'),'3101':('Skechers Glide-Ins','blanco y rosado'),
'3111':('New Balance 509','blanco y gris'),'3084':('New Balance 509','gris plateado'),'3098':('New Balance 509','negro y blanco'),
'3087':('Nike SB Dunk','gris y negro'),'3086':('Nike SB Dunk','gris'),'3090':('Nike SB Dunk','negro y blanco'),
'3102':('Le Coq Sportif','negro'),'3109':('Le Coq Sportif','negro'),'3097':('Hermes Hogan','blanco azul y rojo'),'3092':('Hermes Hogan','negro'),'3105':('Hermes Hogan','negro y gris'),
'3100':('New Balance 509','blanco y gris'),'3096':('New Balance 509','negro y blanco'),'3091':('New Balance 509','gris plateado'),'3085':('New Balance 509','negro')}
def brand(n):
    for b,m in(('Hugo Boss','Hugo Boss'),('New Balance','New Balance'),('Under Armour','Under Armour'),('Skechers','Skechers'),('Lacoste','Lacoste'),('Adidas','Adidas'),('Nike','Nike'),('Puma','Puma'),('Reebok','Reebok')):
        if b.lower() in n.lower():return m
    return 'Otras'
def par(L):
    c=L-10;return c+20 if c<=65 else c+15
def thumb(src,out,W=640,H=800):
    im=Image.open(src).convert('RGB');bg=im.copy();s=max(W/bg.width,H/bg.height);bg=bg.resize((int(bg.width*s)+1,int(bg.height*s)+1),Image.LANCZOS)
    bg=bg.crop(((bg.width-W)//2,(bg.height-H)//2,(bg.width-W)//2+W,(bg.height-H)//2+H)).filter(ImageFilter.GaussianBlur(W*0.037))
    s=min(W/im.width,H/im.height);fg=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);bg.paste(fg,((W-fg.width)//2,(H-fg.height)//2));bg.save(out,quality=90)
rows=json.load(open('/tmp/det/myl_new.json'));new=[];caps=[]
for cod,img,cap in rows:
    name,col=INFO[cod];raw=cap.upper()
    L=int(re.search(r'(\d{2,3})\.000',cap)[1])
    kids='KIDS' in raw
    g='N' if kids else ('H' if 'CABALLERO' in raw else 'D')
    z=list(range(28,36)) if kids else (list(range(40,45)) if g=='H' else [36,37,38,39])
    t='28EUR al 35EUR' if kids else ('40EUR al 44EUR' if g=='H' else '36EUR al 39EUR')
    f='3%s-%s.jpg'%(cod,g)
    if f in byf:continue
    full=name+(' Dama' if g=='D' and False else '')
    src='/tmp/b3src/%s.jpg'%cod;im=Image.open('/tmp/z9/myl/'+img).convert('RGB');im.thumbnail((1280,1600),Image.LANCZOS);im.save(src,quality=92)
    path='%s/%02d_%s'%(OUT,len(caps)+1,f);lab='%s/%s'%(f[:-4],t.lower())
    if pill(im) is None:cover_nn(src,lab,path)
    else:cover3(src,lab,path)
    sn,si=slot();e=dict(f=f,b='B3',n=name,r=['3'+cod],t=t,c=col,z=z,g=g,m=brand(name),s=sn,i=si,u=u,d='9/12');new.append(e);byf[f]=e
    thumb(path,'p/'+f)
    caps.append(dict(f=f,fn=os.path.basename(path),lista=L,cap='*%s* Ref _3%s_\n*$%d.000*\n*%s*\n~%s~'%(name,cod,par(L),t,col)))
D+=new
TW,TH=420,525
for sn in sorted({e['s'] for e in new}):
    sh=Image.new('RGB',(4*TW,3*TH),'white')
    for d in D:
        if d['s']==sn:
            im=Image.open('p/'+d['f']).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);i=d['i'];sh.paste(im,((i%4)*TW+(TW-im.width)//2,(i//4)*TH+(TH-im.height)//2))
    sh.save('s/%03d.jpg'%sn,quality=66,optimize=True)
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(caps,open('/tmp/caps_b3_0912.json','w'),ensure_ascii=False)
print('nuevas',len(new))
for c in caps[:60]:print(c['fn'],'|',c['cap'].replace('\n',' / '))
