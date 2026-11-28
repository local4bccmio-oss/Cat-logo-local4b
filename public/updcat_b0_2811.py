import re,json,os,sys,datetime as dt
exec(open('updcat_b3b4b5_2211.py').read().split("os.chdir")[0])
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
def brand(n):
    for b in('Louis Vuitton','Under Armour','Converse','Vans','Skechers','Burberry','The North Face','On Cloud','Jordan','Adidas','Nike','Puma','New Balance'):
        if b.lower() in n.lower():return b
    return 'Otras'
CS='Chancla Skechers';CN='Chancla Nike';CB='Chancla Burberry'
CN='Chancla Nike';CSB='Chancla Nike SB';PU='Bailarina Puma';LV='Louis Vuitton Trainer'
INFO={'00506':('Jordan Retro 3','negro y dorado'),'00751':(LV,'negro y blanco'),'02785':('Vans Skate','negro y blanco'),'00507':('Jordan 1 Low','negro charol'),'02145':('Nike Dunk Low','blanco y naranja'),'00836':('Jordan Retro 3','negro'),'00892':('Nike Dunk Low','blanco, café y beige'),'01553':('Jordan Retro 11','negro y azul'),'01941':('New Balance 9060','beige y café'),'02784':('Jordan Retro 11 Low','negro y blanco'),'01503':('Adidas Superstar','azul claro'),'02504':('Adidas Superstar','camuflado rosado'),'02515':('Adidas Superstar','camuflado verde'),'00811':('Converse Chuck 70','blanco margaritas'),'02537':('Converse Chuck 70','azul claro margaritas'),'02787':('Jordan Retro 3','blanco y gris'),'02794':('Nike Dunk Low','gris y rosado'),'01244':('Adidas Forum','blanco'),'00859':(LV,'blanco y gris'),'01173':('New Balance 9060','blanco y gris'),'02795':('Nike Air Force 1','negro con brillos'),'02796':('New Balance 9060','café'),
'02756':(CN,'rosado fucsia'),'02743':(CN,'blanco y negro'),'02731':(CN,'camuflado verde'),'02621':(CN,'negro y naranja'),'02736':(CN,'gris oscuro'),'02733':(CN,'café'),'02742':(CSB,'rosado'),'02740':(CN,'negro'),'02745':(CSB,'fucsia'),'02744':(CSB,'blanco y dorado'),'02741':(CSB,'negro'),'02758':(CN,'negro'),'02647':(CN,'negro y blanco'),'02656':(CN,'blanco y negro'),'02648':(CN,'gris'),'00864':('Botas Under Armour','gris azulado'),
'02764':(PU,'negro y rosado'),'02759':(PU,'café y crema'),'02767':(PU,'negro'),'02762':(PU,'crema y negro'),'02769':(PU,'negro y crema')}
OV={'00836':('H',list(range(36,45))),'00892':('H',[36,37,38,39,43]),'00864':('H',[40])}
rows=[x for x in json.load(open('/tmp/w/rows_b0_2811.json')) if x['ref']!='02005']
for x in rows:
    if x['f'].endswith('WA0314.jpg'):x['ref']='00836'
    if x['f'].endswith('WA0315.jpg'):x['ref']='00892'
OUT='/mnt/user-data/uploads/n28b';os.makedirs(OUT,exist_ok=True);caps=[];new=[];nrep=0
import cv2,numpy as np
for r in rows:
    ref=r['ref'];raw=r['raw'].upper()
    if ref in OV:L,z=OV[ref]
    elif 'DAMA' in raw and 'HOMBRE' not in raw:
        L='D';m=re.search(r'DEL (\d+) AL (\d+)',raw);z=list(range(int(m[1]),int(m[2])+1))
    elif 'DAMA' in raw:L='H';z=list(range(36,45))
    elif 'SOLO' in raw:L='H';z=[int(re.search(r'SOLO (\d+)',raw)[1])]
    else:
        L='H';m=re.search(r'DEL (\d+) AL (\d+)',raw);z=list(range(int(m[1]),int(m[2])+1))
    f0='%s-%s.jpg'%(ref,L);ex=[f0] if f0 in byf else []
    P=r['p']+5
    im=Image.open('/tmp/w/b0/'+r['f']).convert('RGB');W,H=im.size
    a=cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR);mk=np.zeros(a.shape[:2],np.uint8);mk[0:int(.13*H),int(.66*W):W]=255
    im=Image.fromarray(cv2.cvtColor(cv2.inpaint(a,mk,7,cv2.INPAINT_TELEA),cv2.COLOR_BGR2RGB))
    tmp='/tmp/w/_t.jpg';im.save(tmp,quality=95)
    if ex:
        f=ex[0];e=byf[f];t=tstr(z);e['z']=z;e['t']=t;name,col=e['n'],e['c'];e['d']=r['d'];e.pop('a',None);e.pop('h',None);nrep+=1
        lab='%s/%s'%(f[:-4],t.lower());make(tmp,lab,'p/'+f,640,800,0)
    else:
        name,col=INFO[ref];t=tstr(z);f='%s-%s.jpg'%(ref,L);lab='%s/%s'%(f[:-4],t.lower())
        sn,si=slot();e=dict(f=f,b='B0',n=name,r=[ref],t=t,c=col,z=z,g=L,m=brand(name),s=sn,i=si,u=u,d=r['d'])
        make(tmp,lab,'p/'+f,640,800,0);new.append(e);byf[f]=e
    fn='%02d_%s'%(len(caps)+1,f);make(tmp,lab,OUT+'/'+fn,1080,1350,0)
    caps.append(dict(f=f,fn=fn,cap='*%s* Ref _%s_\n*$%d.000*\n*%s*\n~%s~'%(name,ref,P,t,col)))
AG=dt.date(2026,11,23);na=0
for d in D+new:
    if d['b']=='B0' and d.get('d') and not d.get('a'):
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
json.dump(caps,open('/tmp/w/caps_b0_2811.json','w'),ensure_ascii=False)
print('nuevas',len(new),'reposts',nrep,'caps',len(caps),'agotado',na)
for c in caps:print(c['fn'],'|',c['cap'].replace('\n',' / '))
