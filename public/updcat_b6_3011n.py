import re,json,os,datetime as dt
from PIL import Image,ImageDraw,ImageFont
os.chdir('/home/claude/cat-logo-local4b/public')
Z='/tmp/b6x/'
SC='/tmp/w/sc30/'
os.makedirs(SC+'b6s30',exist_ok=True)
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
# (imagen, [(cod,letra)], marca/nombre, color, lista, marca-filtro)
Hh,Dd='H','D'
N=[
('IMG-20261130-WA6130.jpg',[('3322','D')],'Nike Retro 1','gris claro, blanco y celeste',70,'Nike','30/11'),
('IMG-20261130-WA6131.jpg',[('3325','D')],'Nike Retro 1','negro charol y blanco',70,'Nike','30/11'),
]
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def mk(src,l1,l2,W,H,out):
    im=Image.open(src).convert('RGB');w,hh=im.size
    im=im.crop((0,int(.12*hh),w,hh))
    hb=round(H*0.12);ph=H-hb
    im=im.resize((W,ph),Image.LANCZOS)
    c=Image.new('RGB',(W,H),'white');c.paste(im,(0,hb));d=ImageDraw.Draw(c)
    f1=ImageFont.truetype(FB,round(W*0.043));f2=ImageFont.truetype(FB,round(W*0.027))
    while d.textlength(l1,font=f1)>W*0.95:f1=ImageFont.truetype(FB,f1.size-1)
    while d.textlength(l2,font=f2)>W*0.95:f2=ImageFont.truetype(FB,f2.size-1)
    d.text((W/2,hb*0.34),l1,font=f1,fill='black',anchor='mm');d.text((W/2,hb*0.74),l2,font=f2,fill='black',anchor='mm')
    c.save(out,quality=90)
def tstr(z):
    return '%dEUR al %dEUR'%(z[0],z[-1])
new=[];caps=[];seen=set()
for k,(img,cods,name,col,lista,mrc,_) in enumerate(N):
    refs=['6'+c for c,l in cods]
    f='-'.join([])  # placeholder
    parts=[]
    for i,(c,l) in enumerate(cods):parts.append(('6'+c if i==0 else c)+'-'+l)
    fn='_'.join(parts)+'.jpg'
    assert fn not in byf,fn
    pair=len(cods)==2 and {cods[0][1],cods[1][1]}=={'D','H'}
    zs=[]
    for c,l in cods:zs.append(list(range(36,40)) if l=='D' else list(range(40,45)))
    z=sorted(set(sum(zs,[])))
    t=' / '.join(tstr(x) for x in sorted(zs,key=lambda x:x[0]))
    g='DH' if pair else cods[0][1]
    l1=' / '.join('6%s-%s'%(c,l) for c,l in cods)
    mk(Z+img,l1,t,640,800,'p/'+fn)
    nn=len(caps)+1
    sendfn='%02d_%s'%(nn,fn)
    mk(Z+img,l1,t,1080,1350,SC+'b6s30/'+sendfn)
    sn,si=slot()
    e=dict(f=fn,b='B6',n=name,r=refs,t=t,c=col,z=z,g=g,m=mrc,s=sn,i=si,u=u,d='30/11')
    new.append(e);byf[fn]=e
    code=' / '.join(refs) if pair else refs[0]
    caps.append(dict(f=fn,fn=sendfn,cap='*%s* Ref _%s_\n*$%d.000*\n*%s*\n~%s~'%(name,code,lista+5,t,col)))
# repostes: fechas
res=json.load(open('/tmp/w/b6_3011n.json'))
nrep=0
for f,(k,sc,_) in res.items():
    if sc<0.8 or k not in byf:continue
    e=byf[k]
    if not e.get('d') or (int(e['d'][3:5]),int(e['d'][:2]))<(11,30):e['d']='30/11'
    e.pop('a',None);nrep+=1
AG=dt.date(2026,11,26);na=0
for d in D+new:
    if d['b']!='B6' or not d.get('d'):continue
    q=dt.date(2026,int(d['d'][3:5]),int(d['d'][:2]))
    if q<=AG or len(d['z'])<=3:d['a']=1;na+=1
D+=new
TW,TH=420,525
for sn in sorted({e['s'] for e in new}):
    sh=Image.new('RGB',(4*TW,3*TH),'white')
    for d in D:
        if d['s']==sn:
            im=Image.open('p/'+d['f']).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);i=d['i'];sh.paste(im,((i%4)*TW+(TW-im.width)//2,(i//4)*TH+(TH-im.height)//2))
    sh.save('s/%03d.jpg'%sn,quality=66,optimize=True)
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(caps,open('/tmp/w/caps_b6_3011.json','w'),ensure_ascii=False)
print('nuevas',len(new),'reposts',nrep,'agotado',na)
for c in caps:print(c['fn'],'|',c['cap'].replace('\n',' / '))
