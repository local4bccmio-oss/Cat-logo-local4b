import re,json,os,shutil
from PIL import Image,ImageDraw,ImageFont,ImageFilter
os.chdir('/home/claude/cat-logo-local4b/public')
Z='/home/claude/b6z1512/x/'
FP='/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf'
ph=json.load(open('/home/claude/b6z1512/ph.json'))
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
OUT='/home/claude/send_b6_1512';shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT)
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
H45,D39,DD='40EUR al 44EUR','36EUR al 39EUR','36EUR al 39EUR / 40EUR al 44EUR'
# idx: (ficha, nombre, marca, color, g, [refs], tallas, cuadre, venta)
def z(a,b):return list(range(a,b+1))
R=lambda g,c,n,m,col,zz,t,cu,ve,refs=None:dict(g=g,c=c,n=n,m=m,col=col,z=zz,t=t,cu=cu,ve=ve,refs=refs or ['6'+c])
SP={
1:R('H','3825','Le Coq','Otras','negro y rojo',z(40,44),H45,95,110),
2:R('H','3827','Le Coq','Otras','negro',z(40,44),H45,95,110),
3:R('H','3828','Le Coq','Otras','blanco, beige y azul',z(40,44),H45,95,110),
4:R('H','3829','Le Coq','Otras','negro',z(40,44),H45,95,110),
5:R('H','3826','Le Coq','Otras','negro y blanco',z(40,44),H45,95,110),
6:R('D','3821','Louis Vuitton','Louis Vuitton','crema y beige',z(36,42),'36EUR al 42EUR',110,125),
7:R('H','3484','Nike 7 Cámaras','Nike','negro y amarillo',z(40,44),H45,90,105),
8:R('H','3483','Nike 7 Cámaras','Nike','negro y blanco',z(40,44),H45,90,105),
9:R('H','3485','Nike 7 Cámaras','Nike','verde oliva',z(40,44),H45,90,105),
10:R('H','3824','Nike For One','Nike','blanco',z(40,44),H45,100,115),
11:R('D','3839','Adidas Adizero','Adidas','blanco, azul y turquesa',z(36,39),D39,100,115),
12:R('D','3838','Adidas Adizero','Adidas','gris y blanco',z(36,39),D39,100,115),
13:R('H','3837','Adidas Hyperboost','Adidas','negro y vinotinto',z(40,45),'40EUR al 45EUR',80,95),
14:R('H','3831','Adidas Hyperboost','Adidas','blanco, rosado y negro',z(40,44),H45,80,95),
15:R('H','3830','Adidas Hyperboost','Adidas','negro y morado',z(40,44),H45,80,95),
16:R('H','3836','Adidas Hyperboost','Adidas','negro tornasol',z(40,44),H45,80,95),
17:R('D','3822','Adidas Samba','Adidas','blanco y rosado',z(36,39),D39,65,85),
18:R('D','3840','Adidas Spezial','Adidas','blanco y café',z(36,39),D39,70,85),
19:R('D','3741','New Balance 530','New Balance','blanco, rosado y vinotinto',z(36,39),D39,75,90),
20:R('D','3823','Adidas Samba','Adidas','blanco y gris',z(36,39),D39,65,85),
21:R('D','3813','New Balance 983','New Balance','gris y café',z(36,39),D39,75,90),
22:R('H','3816','New Balance 983','New Balance','negro',z(40,44),H45,75,90),
23:R('DH','3815','New Balance 983','New Balance','gris y blanco',z(36,44),DD,75,90,['63815','63814']),
24:R('DH','3817','New Balance 983','New Balance','gris y blanco',z(36,44),DD,75,90,['63817','63818']),
26:R('D','3517','Nike Balleili','Nike','blanco y vinotinto',z(36,39),D39,80,95),
}
FN={23:'63815-D_3814-H.jpg',24:'63817-H_3818-D.jpg'}
def prep(src,label,out):
    im=Image.open(src).convert('RGB');t=int(im.height*0.065);im=im.crop((0,t,im.width,im.height))
    sc=min(1080/im.width,1350/im.height);im=im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS)
    dr=ImageDraw.Draw(im);size=46;fo=ImageFont.truetype(FP,size);tw=dr.textlength(label,font=fo)
    while tw>1000 and size>26:size-=2;fo=ImageFont.truetype(FP,size);tw=dr.textlength(label,font=fo)
    a,b=24,24;c=int(a+tw+36);e=b+size+26
    dr.rounded_rectangle((a,b,c,e),radius=16,fill='white');dr.text((a+18,b+(e-b-size)/2-4),label,font=fo,fill='black')
    im.save(out,quality=68,optimize=True)
def thumb(src,out,W=640,H=800):
    im=Image.open(src).convert('RGB');bg=im.copy();s=max(W/bg.width,H/bg.height);bg=bg.resize((int(bg.width*s)+1,int(bg.height*s)+1),Image.LANCZOS)
    bg=bg.crop(((bg.width-W)//2,(bg.height-H)//2,(bg.width-W)//2+W,(bg.height-H)//2+H)).filter(ImageFilter.GaussianBlur(W*0.037))
    s=min(W/im.width,H/im.height);fg=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);bg.paste(fg,((W-fg.width)//2,(H-fg.height)//2));bg.save(out,quality=90)
new=[];caps=[];ims={}
def money(n):return '$%d.000'%n
for k in list(SP)+[27,28]:
    img=ph[k][0]
    if k in SP:
        s=SP[k];fn=FN.get(k,'6%s-%s.jpg'%(s['c'],s['g']));d=dict(f=fn,b='B6',n=s['n'],r=s['refs'],t=s['t'],c=s['col'],z=s['z'],g=s['g'],m=s['m'],s=0,i=0,u=u,d='15/12')
        sn,si=slot();d['s']=sn;d['i']=si;new.append(d);byf[fn]=d;cu=s['cu'];ve=s['ve']
    else:
        fn={27:'63592-H.jpg',28:'63591-D.jpg'}[k];d=byf[fn];d['d']='15/12';d.pop('a',None);d.pop('h',None)
        est={27:85,28:70}[k];cu=est;ve=est+15
    path='%s/%02d_%s'%(OUT,k,fn);prep(Z+img,fn[:-4]+'/'+d['t'].lower().replace('eur','eur'),path)
    if k in SP:
        thumb(path,'p/'+fn);ims.setdefault(d['s'],{})[d['i']]=Image.open('p/'+fn)
    refs=' / '.join(d['r']);cap='*%s* Ref _%s_\n*%s*%s\n*%s*\n~%s~'%(d['n'],refs,money(ve),' 🔥 Promoción' if cu<=60 else '',d['t'],d['c'])
    caps.append(dict(k=k,f=fn,fn=os.path.basename(path),cap=cap,cuadre=cu,venta=ve,nuevo=k in SP))
TW,TH=420,525
for sn,mp in ims.items():
    p='s/%03d.jpg'%sn
    sh=Image.open(p).convert('RGB') if os.path.exists(p) else Image.new('RGB',(4*TW,3*TH),'white')
    for i,im in mp.items():
        t_=im.copy();t_.thumbnail((TW,TH),Image.LANCZOS);sh.paste(t_,((i%4)*TW+(TW-t_.width)//2,(i//4)*TH+(TH-t_.height)//2))
    sh.save(p,quality=66,optimize=True)
D+=new
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(caps,open('/tmp/caps_b6_1512.json','w'),ensure_ascii=False)
print('nuevas',len(new),'total',len(D))
for c in caps:print(c['k'],c['fn'],'|',c['cap'].replace('\n',' / '),'| cuadre',c['cuadre'])
