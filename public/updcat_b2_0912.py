import re,json,os,sys,shutil
sys.path.insert(0,'/tmp')
from b9cover import cover
from PIL import Image,ImageFilter
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
OUT='/home/claude/send_b2_9dic';shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT)
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
def price(L):return L+10 if L-10<=65 else L+5
# cod,g,lista,foto
R=[("607","D",75,"IMG-20261124-WA6211"),("729","H",75,"IMG-20261209-WA3599"),("953","D",80,"IMG-20261201-WA5642"),("1257","D",70,"IMG-20261209-WA3600"),("1259","D",70,"IMG-20261209-WA3601"),("1260","D",130,"IMG-20261209-WA3602"),("726","D",70,"IMG-20261209-WA3603"),("1232","H",70,"IMG-20261209-WA3604"),("1140","H",70,"IMG-20261209-WA3605"),("1128","H",75,"IMG-20261129-WA1823"),("873","H",80,"IMG-20261209-WA3606"),("1258","H",75,"IMG-20261209-WA3607"),("1261","D",75,"IMG-20261209-WA3608")]
INFO={'1257':('Adidas Samba','negro y blanco'),'1259':('Adidas Samba','marrón y crema'),'1260':('Nike Air Max 95','vinotinto y rosado'),'726':('Nike','negro y blanco'),'1258':('Jordan','azul turquesa y verde neón'),'1261':('Nike Metcon','gris y rosado')}
def thumb(src,out,W=640,H=800):
    im=Image.open(src).convert('RGB');bg=im.copy();s=max(W/bg.width,H/bg.height);bg=bg.resize((int(bg.width*s)+1,int(bg.height*s)+1),Image.LANCZOS)
    bg=bg.crop(((bg.width-W)//2,(bg.height-H)//2,(bg.width-W)//2+W,(bg.height-H)//2+H)).filter(ImageFilter.GaussianBlur(W*0.037))
    s=min(W/im.width,H/im.height);fg=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);bg.paste(fg,((W-fg.width)//2,(H-fg.height)//2));bg.save(out,quality=90)
new=[];caps=[];nrep=0
for k,(c,g,L,f) in enumerate(R,1):
    fn='M2%s-%s.jpg'%(c,g);z=[36,37,38,39] if g=='D' else [40,41,42,43,44];t='36EUR al 39EUR' if g=='D' else '40EUR al 44EUR'
    if fn in byf:
        d=byf[fn];nrep+=1;d['d']='9/12';d.pop('a',None);d.pop('h',None);n,col=d['n'],d['c'];d['t']=t;d['z']=z
    else:
        n,col=INFO[c];sn,si=slot();m=n.split()[0]
        d=dict(f=fn,b='B2',n=n,r=['2'+c],t=t,c=col,z=z,g=g,m={'On':'On Cloud'}.get(m,m),s=sn,i=si,u=u,d='9/12');new.append(d);byf[fn]=d
    lab='M2%s-%s/%s'%(c,g,t.lower())
    path='%s/%02d_%s'%(OUT,k,fn);cover('/tmp/m2z/%s.jpg'%f,lab,path,force=(c=='1128'))
    thumb(path,'p/'+fn)
    caps.append(dict(f=fn,fn=os.path.basename(path),cap='*%s* Ref _2%s_\n*$%d.000*\n*%s*\n~%s~'%(n,c,price(L),t,col),lista=L))
D+=new
TW,TH=420,525
for sn in sorted({e['s'] for e in new}):
    sh=Image.new('RGB',(4*TW,3*TH),'white')
    for d in D:
        if d['s']==sn:
            im=Image.open('p/'+d['f']).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);i=d['i'];sh.paste(im,((i%4)*TW+(TW-im.width)//2,(i//4)*TH+(TH-im.height)//2))
    sh.save('s/%03d.jpg'%sn,quality=66,optimize=True)
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(caps,open('/tmp/caps_b2_0912.json','w'),ensure_ascii=False)
print('nuevas',len(new),'reposts',nrep)
for c in caps:print(c['fn'],'|',c['cap'].replace('\n',' / '))
