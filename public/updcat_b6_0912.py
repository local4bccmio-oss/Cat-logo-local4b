import re,json,os,sys,shutil
sys.path.insert(0,'/tmp');sys.path.insert(0,'/tmp/det')
from b9pad import cover3,cover_nn
from b9cover import pill
from PIL import Image,ImageFilter
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
def thumb(src,out,W=640,H=800):
    im=Image.open(src).convert('RGB');bg=im.copy();s=max(W/bg.width,H/bg.height);bg=bg.resize((int(bg.width*s)+1,int(bg.height*s)+1),Image.LANCZOS)
    bg=bg.crop(((bg.width-W)//2,(bg.height-H)//2,(bg.width-W)//2+W,(bg.height-H)//2+H)).filter(ImageFilter.GaussianBlur(W*0.037))
    s=min(W/im.width,H/im.height);fg=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);bg.paste(fg,((W-fg.width)//2,(H-fg.height)//2));bg.save(out,quality=90)
OUT='/home/claude/send_b6_9dic';shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT);new=[]
for img,f,r,g,t,z,lab in(('IMG-20261208-WA1444.jpg','63501-D_3502-H.jpg',['63501','63502'],'DH','36EUR al 39EUR / 40EUR al 44EUR',[36,37,38,39,40,41,42,43,44],'63501-D/63502-H'),('IMG-20261208-WA1445.jpg','63503-H.jpg',['63503'],'H','40EUR al 44EUR',[40,41,42,43,44],'63503-H')):
    if f in byf:continue
    src='/tmp/b1src/'+f;im=Image.open('/tmp/z9/cej/'+img).convert('RGB');im.thumbnail((1280,1600),Image.LANCZOS);im.save(src,quality=92)
    path=OUT+'/'+f
    if pill(im) is None:cover_nn(src,lab,path)
    else:cover3(src,lab,path)
    sn,si=slot();e=dict(f=f,b='B6',n='Adidas Bounce',r=r,t=t,c='negro y blanco' if 'H.jpg' in f and '63503' not in f else 'negro, blanco y rojo',z=z,g=g,m='Adidas',s=sn,i=si,u=u,d='9/12');new.append(e);byf[f]=e;thumb(path,'p/'+f)
D+=new
# fechas repostes por embedding (sim>=.955)
upd=0
for k,b in(('cej','B6'),('fym','B5')):
    for x in json.load(open('/tmp/det/dd_%s.json'%k)):
        if x['sim']>=.955 and x['match'] in byf and byf[x['match']]['b']==b:
            d=byf[x['match']]
            if d['d']!='9/12':upd+=1
            d['d']='9/12';d.pop('a',None);d.pop('h',None)
TW,TH=420,525
for sn in sorted({e['s'] for e in new}):
    sh=Image.new('RGB',(4*TW,3*TH),'white')
    for d in D:
        if d['s']==sn:
            im=Image.open('p/'+d['f']).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);i=d['i'];sh.paste(im,((i%4)*TW+(TW-im.width)//2,(i//4)*TH+(TH-im.height)//2))
    sh.save('s/%03d.jpg'%sn,quality=66,optimize=True)
open('index.html','w',encoding='utf-8').write(h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):])
print('nuevas',len(new),'fechas',upd)
