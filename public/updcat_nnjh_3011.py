import re,json,os
exec(open('updcat_b3b4b5_2211.py').read().split("os.chdir")[0])
import onnxruntime as ort
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
N=json.load(open('/tmp/w/nn_3011_m.json'));AMB={x['f'] for x in json.load(open('/tmp/w/nn_amb.json'))}
REPOST_FORCE={'IMG-20260928-WA0768.jpg':'4nov_43_Fr01-H.jpg','IMG-20261124-WA1055.jpg':'18nov_02_Fr01-DH.jpg','IMG-20261124-WA1054.jpg':'4nov_41_Fr01-D.jpg','IMG-20261124-WA1053.jpg':'18nov_13_Fr01-D.jpg'}
# nombre, color por foto (nuevas)
NEWC={'IMG-20261123-WA1062.jpg':'azul jean y blanco','IMG-20261123-WA1064.jpg':'negro','IMG-20261123-WA1065.jpg':'negro','IMG-20261123-WA1066.jpg':'café y beige','IMG-20261104-WA1349.jpg':'negro','IMG-20260923-WA0575.jpg':'negro','IMG-20261123-WA1069.jpg':'beige y blanco','IMG-20261123-WA1071.jpg':'negro suela roja','IMG-20261027-WA0970.jpg':'negro y rojo','IMG-20261123-WA1073.jpg':'gris oscuro y negro','IMG-20260929-WA0724.jpg':'negro y rojo','IMG-20261102-WA0102.jpg':'negro charol','IMG-20260922-WA0611.jpg':'blanco','IMG-20260928-WA0779.jpg':'blanco y beige','IMG-20260928-WA0781.jpg':'café','IMG-20260621-WA0219.jpg':'negro','IMG-20261123-WA1078.jpg':'negro y café','IMG-20261123-WA1079.jpg':'negro','IMG-20261008-WA0827.jpg':'negro y gris','IMG-20261123-WA1081.jpg':'negro y dorado','IMG-20261124-WA1051.jpg':'negro suela roja','IMG-20261124-WA1047.jpg':'azul jean y blanco','IMG-20261124-WA1048.jpg':'verde agua y blanco','IMG-20261124-WA1049.jpg':'negro','IMG-20261124-WA1050.jpg':'café y blanco','IMG-20261124-WA1052.jpg':'blanco y azul jean','IMG-20261110-WA1075.jpg':'café','IMG-20261110-WA1076.jpg':'negro'}
OUT='/mnt/user-data/uploads/n30j';os.makedirs(OUT,exist_ok=True);caps=[];new=[];nrep=0;seen=set()
nb={d['f']:d for d in D if d['b']=='NN'}
cnt={}
for x in N:
    f=x['f']
    if f in seen:continue
    seen.add(f);d8=x['d'][:2];cnt[d8]=cnt.get(d8,0)+1
    txt=x['cap'];src='/tmp/w/n30/z3/'+f
    m=re.search(r'\*([A-ZÁÉÍÓÚ ]+?)\s*(DAMA Y HOMBRE|HOMBRE Y DAMA|DAMA DAMA|DAMA|HOMBRE)\*',txt)
    nombre=m[1].strip().title();gt=m[2];g='DH' if ' Y ' in gt else ('D' if gt.startswith('DAMA') else 'H')
    if nombre.startswith('Sandalia'):pass
    tl=[int(q) for q in re.search(r'TALLAS ([\d ]+?)\*',txt)[1].split()]
    price=int(re.search(r'(\d+)\.000',txt)[1])+10;tula='INCLUYE TULA' in txt
    t_='36EUR al 39EUR' if g=='D' else ('40EUR al 44EUR' if g=='H' else '36EUR al 44EUR')
    code='Fr01-'+g;lab='%s/%s'%(code,t_.lower())
    isnew=(f in NEWC)
    if isnew:
        ff='%snov_%02d_%s.jpg'%(d8,cnt[d8],code);col=NEWC[f]
        assert ff not in byf,ff
        sn,si=slot();e=dict(f=ff,b='NN',n=nombre,r=[code],t=t_,c=col,z=tl,g=g,m=nombre.split()[0],d=x['d'],s=sn,i=si,u=u)
        make(src,lab,'p/'+ff,640,800,0);new.append(e);byf[ff]=e;fnm=ff
        k=len(caps)+1;make(src,lab,OUT+'/%02d_%s'%(k,ff),1080,1350,0)
        caps.append(dict(f=ff,fn='%02d_%s'%(k,ff),cap='*%s* Ref _%s_\n*$%d.000*\n*%s*\n~%s~%s'%(nombre,code,price,t_,col,'\n🎒 _incluye tula_' if tula else '')))
    else:
        mf=REPOST_FORCE.get(f)
        if not mf:
            for a,b,c in x['m']:
                if byf.get(a,{}).get('b')=='NN':mf=a;break
        if not mf:print('SIN MATCH NN',f,x['m']);continue
        e=byf[mf];e['d']=x['d'];e.pop('a',None);e.pop('h',None);nrep+=1
# ---- Johan
J=json.load(open('/tmp/w/johan_3011.json'))
JR={'IMG-20261118-WA1014.jpg':'Joh-D_12_gucci.jpg','IMG-20261102-WA0077.jpg':'Joh-DH_01_gucci-bota.jpg','IMG-20260802-WA0199.jpg':'Joh-D_10_coach.jpg','IMG-20261108-WA0105.jpg':'Joh-DH_02_coach.jpg','IMG-20261119-WA1271.jpg':'Joh-H_05_hugo-boss.jpg','IMG-20261102-WA0072.jpg':None,'IMG-20260819-WA1242.jpg':None,'IMG-20261109-WA1092.jpg':'Joh-D_13_gucci.jpg','IMG-20260923-WA0205.jpg':'Joh-D_09_coach.jpg','IMG-20261109-WA0895.jpg':None}
jf={}
for x in J:
    if x['cap'] and '$' in x['cap']:jf[x['f'][-9:]]=x
NEWJ=[('A1242.jpg','Joh-H_08_hugo-boss.jpg','negro y blanco'),('A0072.jpg','Joh-H_09_hugo-boss.jpg','negro suela roja'),('A0895.jpg','Joh-H_10_hugo-boss.jpg','negro, blanco y rojo')]
RJ={'A1014.jpg':'Joh-D_12_gucci.jpg','A0077.jpg':'Joh-DH_01_gucci-bota.jpg','A0199.jpg':'Joh-D_10_coach.jpg','A0105.jpg':'Joh-DH_02_coach.jpg','A1271.jpg':'Joh-H_05_hugo-boss.jpg','A1092.jpg':'Joh-D_13_gucci.jpg','A0205.jpg':'Joh-D_09_coach.jpg'}
nj=0
for k,f in RJ.items():
    e=byf[f];e['d']='29/11';e.pop('a',None);e.pop('h',None);nj+=1
for k,ff,col in NEWJ:
    x=jf[k];src='/tmp/w/n30/z2/'+x['f'];assert ff not in byf
    t_='40EUR al 44EUR';lab='Joh-H/%s'%t_.lower();sn,si=slot()
    e=dict(f=ff,b='JH',n='Hugo Boss',r=['Joh-H'],t=t_,c=col,z=[40,41,42,43,44],g='H',m='Hugo Boss',d='27/11',s=sn,i=si,u=u);new.append(e);byf[ff]=e
    make(src,lab,'p/'+ff,640,800,0);kk=len(caps)+1;make(src,lab,OUT+'/%02d_%s'%(kk,ff),1080,1350,0)
    caps.append(dict(f=ff,fn='%02d_%s'%(kk,ff),cap='*Hugo Boss* Ref _Joh-H_\n*$95.000*\n*%s*\n~%s~\n🎒 _Incluye tula_'%(t_,col)))
D+=new
TW,TH=420,525
for sn in sorted({e['s'] for e in new}):
    sh=Image.new('RGB',(4*TW,3*TH),'white')
    for d in D:
        if d['s']==sn:
            im=Image.open('p/'+d['f']).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);i=d['i'];sh.paste(im,((i%4)*TW+(TW-im.width)//2,(i//4)*TH+(TH-im.height)//2))
    sh.save('s/%03d.jpg'%sn,quality=66,optimize=True)
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(caps,open('/tmp/w/caps_nnjh_3011.json','w'),ensure_ascii=False)
print('nuevas',len(new),'reposts NN',nrep,'reposts Johan',nj)
for c in caps:print(c['fn'],'|',c['cap'].replace('\n',' / '))
