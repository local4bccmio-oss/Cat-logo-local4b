import re,json,os,glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter
exec(open('updcat_nn_b7_2211.py').read().split("os.chdir")[0].split("import onnxruntime as ort")[1].split("\n",1)[1])  # make()
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
OUT='/mnt/user-data/uploads/hv1201/';os.makedirs(OUT,exist_ok=True)
Z='/tmp/zh/';src=lambda k:glob.glob(Z+'IMG-*-WA%s.jpg'%k)[0]
tD='36EUR al 39EUR';tH='40EUR al 44EUR'
# (foto, repost_f o None, nombre, code, g, tallas, color, precio venta, tula, z)
R=[
('5694','71040-D.jpg',None,None,None,None,None,100,0,None),
('5695','71041-D.jpg',None,None,None,'36EUR al 37EUR',None,95,0,[36,37]),
('5715','71039-D.jpg',None,None,None,'36EUR al 38EUR',None,95,0,[36,37,38]),
('5560',None,'On Cloud Tilt','75560-D','D','36EUR','blanco lila',95,0,[36]),
('5719','71042-H.jpg',None,None,None,None,None,100,0,None),
('1333',None,'On Cloud Running','71333-H','H',tH,'negro',90,0,[40,41,42,43,44]),
('1340',None,'Adidas Rayo','71340-D','D',tD,'celeste blanco',105,0,None),
('1343',None,'Adidas Rayo','71343-D','D',tD,'blanco verde menta y morado',105,0,None),
('5652',None,'Adidas Rayo','75652-D','D',tD,'blanco verde menta y morado',105,0,None),
('5655',None,'Adidas Rayo','75655-D','D',tD,'blanco gris crema',105,0,None),
('5640',None,'Nike V2K','75640-D','D',tD,'blanco gris plata',90,0,None),
('5641',None,'Nike V2K','75641-D','D',tD,'crema beige',90,0,None),
('5643',None,'Nike V2K','75643-D','D',tD,'rosado lila',90,0,None),
('6147',None,'Nike V2K','76147-D','D',tD,'blanco rosado',90,0,None),
('5649',None,'Nike Travis','75649-H','H',tH,'blanco goma',100,0,None),
('5654',None,'Nike Skay','75654-D','D',tD,'blanco y negro',95,0,None),
('5036','Joh-H_10_hugo-boss.jpg',None,None,None,None,None,95,1,None),
('5742','Joh-H_09_hugo-boss.jpg',None,None,None,None,None,95,1,None),
('5740','Joh-H_05_hugo-boss.jpg',None,None,None,None,None,95,1,None),
('5037','Joh-D_09_coach.jpg',None,None,None,None,None,95,1,None),
('5737','Joh-D_10_coach.jpg',None,None,None,None,None,95,1,None),
('5738','Joh-DH_02_coach.jpg',None,None,None,None,None,95,1,None),
('5659',None,'Coach','Joh-D','D',tD,'negro monograma',95,1,None),
('5660',None,'Coach','Joh-D','D',tD,'café beige crema',95,1,None),
('5739','Joh-D_12_gucci.jpg',None,None,None,None,None,95,1,None),
('5743','Joh-D_13_gucci.jpg',None,None,None,None,None,95,1,None),
('5657',None,'Gucci','Joh-D','D',tD,'negro y blanco',95,1,None),
]
new=[];touched=set();caps=[];jn=17
for n,(k,rf,nom,code,g,t_,col,price,tula,z_) in enumerate(R,1):
    if rf:
        d=byf[rf];d['d']='1/12';d.pop('a',None);d.pop('h',None)
        if t_:d['t']=t_;d['z']=z_
        nombre=d['n'];code=d['r'][0];t_=d['t'];col=d['c'];f=rf
        if d['b']=='B7':code=d['r'][0]
    else:
        zz=z_ or ([36,37,38,39] if g=='D' else [40,41,42,43,44])
        if code=='Joh-D':
            f='Joh-D_%d_%s.jpg'%(jn,nom.lower());jn+=1
        else:f=code+'.jpg'
        sn,si=slot();d=dict(f=f,b='JH' if code.startswith('Joh') else 'B7',n=nom,r=[code],t=t_,c=col,z=zz,g=g,m=nom.split()[0],d='1/12',s=sn,i=si,u=u)
        if d['b']=='B7':d['j']=''
        lab='%s/%s'%(code if code.startswith('Joh') else f[:-4],t_.lower())
        make(src(k),lab,'p/'+f,640,800);new.append(d);touched.add(sn);nombre=nom
    lab=('%s/%s'%(code,t_.lower())) if code.startswith('Joh') else ('%s/%s'%(f[:-4],t_.lower()))
    make(src(k),lab,OUT+'%02d_%s'%(n,f),1080,1350)
    ref=code if not code.startswith('7') else code
    cap='*%s* Ref _%s_\n*$%d.000*\n*%s*\n~%s~%s'%(nombre,ref,price,t_,col,'\n🎒 _incluye tula_' if tula else '')
    caps.append(dict(f=f,fn='%02d_%s'%(n,f),cap=cap,k=k))
D+=new
TW,TH=420,525
for sn in sorted(touched):
    sh=Image.new('RGB',(4*TW,3*TH),'white')
    for d in D:
        if d['s']==sn:
            im=Image.open('p/'+d['f']).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);i=d['i'];sh.paste(im,((i%4)*TW+(TW-im.width)//2,(i//4)*TH+(TH-im.height)//2))
    sh.save('s/%03d.jpg'%sn,quality=66,optimize=True)
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
os.makedirs('/tmp/w',exist_ok=True);json.dump(caps,open('/tmp/w/caps_b7_0112.json','w'),ensure_ascii=False)
print('nuevas',len(new),'sprites',sorted(touched))
for c in caps:print(c['fn'],'|',c['cap'].replace('\n',' / '))
