import re,json,os,sys,shutil
sys.path.insert(0,'/tmp')
from b9cover import cover
from PIL import Image,ImageFilter
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
OUT='/home/claude/send9dic';shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT)
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
def price(L):return L+10 if L-10<=65 else L+5
# cod,g,lista,foto,nombre,color
R=[("848","D",70,"IMG-20261124-WA1777"),("252","H",90,"IMG-20261209-WA1493"),("722","D",85,"IMG-20261209-WA1494"),("658","H",85,"IMG-20261209-WA1495"),("280","H",85,"IMG-20261209-WA1496"),("1169","D",80,"IMG-20261209-WA1629"),("1035","H",90,"IMG-20261209-WA2231"),("558","D",85,"IMG-20261209-WA2572"),("657","D",85,"IMG-20261209-WA2573"),("1061","D",90,"IMG-20261209-WA2574"),("279","D",85,"IMG-20261209-WA2576"),("1102","H",85,"IMG-20261209-WA3543"),("1015","D",85,"IMG-20261209-WA3544"),("619","H",80,"IMG-20261209-WA3545"),("617","D",80,"IMG-20261209-WA3546"),("769","D",80,"IMG-20261209-WA3547"),("577","D",80,"IMG-20261209-WA3548"),("916","D",80,"IMG-20261209-WA3549"),("1183","H",95,"IMG-20261209-WA3550"),("1181","H",95,"IMG-20261209-WA3551"),("1180","H",95,"IMG-20261209-WA3552"),("1179","D",95,"IMG-20261209-WA3553"),("1182","D",95,"IMG-20261209-WA3554"),("197","D",85,"IMG-20261209-WA3555")]
INFO={'252':('Adidas Adizero','azul y blanco'),'722':('Adidas Súper Mag','negro y blanco'),'658':('Adidas Glow','negro y blanco'),'280':('Adidas','negro y blanco'),'1035':('Adidas Response 2','negro y blanco'),'657':('Adidas Glow','negro y blanco'),'279':('Adidas','negro y blanco'),'1102':('On Cloud','blanco y gris'),'1015':('On Cloud','crema y gris'),'916':('On Cloud','blanco'),'1183':('On Cloud','blanco y verde lima'),'1181':('On Cloud','gris claro y blanco'),'1180':('On Cloud','negro y blanco'),'1179':('On Cloud','negro y blanco'),'1182':('On Cloud','crema y vinotinto')}
def thumb(src,out,W=640,H=800):
    im=Image.open(src).convert('RGB');bg=im.copy();s=max(W/bg.width,H/bg.height);bg=bg.resize((int(bg.width*s)+1,int(bg.height*s)+1),Image.LANCZOS)
    bg=bg.crop(((bg.width-W)//2,(bg.height-H)//2,(bg.width-W)//2+W,(bg.height-H)//2+H)).filter(ImageFilter.GaussianBlur(W*0.037))
    s=min(W/im.width,H/im.height);fg=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);bg.paste(fg,((W-fg.width)//2,(H-fg.height)//2));bg.save(out,quality=90)
new=[];caps=[];nrep=0
for k,(c,g,L,f) in enumerate(R,1):
    fn='A9%s-%s.jpg'%(c,g);z=[36,37,38,39] if g=='D' else [40,41,42,43,44];t='36EUR al 39EUR' if g=='D' else '40EUR al 44EUR'
    if fn in byf:
        d=byf[fn];nrep+=1;d['d']='9/12';d.pop('a',None);d.pop('h',None);n,col=d['n'],d['c'];d['t']=t;d['z']=z
    else:
        n,col=INFO[c];sn,si=slot();m=n.split()[0]
        d=dict(f=fn,b='B9',n=n,r=['9'+c],t=t,c=col,z=z,g=g,m={'On':'On Cloud'}.get(m,m),s=sn,i=si,u=u,d='9/12');new.append(d);byf[fn]=d
    lab='A9%s-%s/%s'%(c,g,t.lower())
    path='%s/%02d_%s'%(OUT,k,fn);cover('/tmp/a1/%s.jpg'%f,lab,path)
    thumb(path,'p/'+fn)
    caps.append(dict(f=fn,fn=os.path.basename(path),cap='*%s* Ref _9%s_\n*$%d.000*\n*%s*\n~%s~'%(n,c,price(L),t,col),lista=L))
D+=new
TW,TH=420,525
for sn in sorted({e['s'] for e in new}):
    sh=Image.new('RGB',(4*TW,3*TH),'white')
    for d in D:
        if d['s']==sn:
            im=Image.open('p/'+d['f']).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);i=d['i'];sh.paste(im,((i%4)*TW+(TW-im.width)//2,(i//4)*TH+(TH-im.height)//2))
    sh.save('s/%03d.jpg'%sn,quality=66,optimize=True)
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(caps,open('/tmp/caps_b9_0912.json','w'),ensure_ascii=False)
print('nuevas',len(new),'reposts',nrep)
for c in caps:print(c['fn'],'|',c['cap'].replace('\n',' / '))
