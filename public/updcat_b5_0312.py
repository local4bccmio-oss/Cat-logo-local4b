import re,json,os,sys
exec(open('updcat_b3b4b5_2211.py').read().split("os.chdir")[0])
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
SC='/home/claude/b5send/';os.makedirs(SC,exist_ok=True)
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
P=json.load(open('/tmp/fym/posts.json'))
INF={3:('Adidas Hyperboost','Adidas','blanco, fucsia y morado'),4:('Adidas Hyperboost','Adidas','blanco y turquesa'),5:('Adidas Hyperboost','Adidas','blanco y amarillo neón'),
32:('Jordan Retro 1 Low','Jordan','blanco y azul jean'),33:('Jordan Retro 1 Low','Jordan','rosado y rojo'),34:('Retro 1 Travis','Jordan','blanco, rosado y rojo'),
35:('Adidas Samba WTR','Adidas','café y crema'),36:('Amiri','Otras','rosado'),37:('Amiri','Otras','azul y blanco'),38:('Amiri','Otras','blanco y negro'),39:('Amiri','Otras','negro'),
40:('Puma 180','Puma','crema y gris oscuro'),41:('Puma 180','Puma','negro y crema'),44:('Puma 180','Puma','negro'),46:('Dolce Gabbana','Otras','blanco'),
48:('New Balance 530','New Balance','blanco, beige y café'),49:('New Balance 530','New Balance','blanco y plateado'),50:('New Balance 530','New Balance','blanco y rosado'),51:('New Balance 530','New Balance','negro y blanco'),52:('New Balance 530','New Balance','crema y blanco'),55:('Dior B30','Otras','gris y blanco')}
def psz(s):
    z=[]
    for tk in s.split('-'):
        m=re.match(r'\s*(\d+)\s*al\s*(\d+)',tk)
        if m:z+=list(range(int(m[1]),int(m[2])+1))
        else:z.append(int(re.match(r'\s*(\d+)',tk)[1]))
    return sorted(set(z))
caps=[];new=[];rep=0
def dkey(s):return (int(s[3:5]),int(s[:2]))
for n,p in enumerate(P):
    t=' '.join(x for x in p[2] if x.strip());m=re.search(r'Ref:\s*([\d-]+)',t)
    if not m:continue
    refs5=m[1].split('-')
    if n not in INF:
        for e in D:
            if e['b']=='B5' and e['r']==['5'+x for x in refs5]:
                if dkey('03/12')>dkey(e.get('d') or '01/01'):e['d']='03/12'
                e.pop('a',None);rep+=1
        continue
    name,mar,col=INF[n];lista=int(re.search(r'(\d+)\.000',re.search(r'(?i)precio\W*\*?\W*([\d.]+)',t)[0]+'')[1]) if False else int(re.search(r'(?i)precio[^\d]*(\d+)\.000',t)[1])
    cj=re.search(r'(?i)CAJA\W*(\d+)\.000',t);cj=int(cj[1]) if cj else 0
    z=psz(re.search(r'\(\s*(?i:euro)\s*([^)]*)\)',t)[1]);cost=lista-10;Pb=cost+(20 if cost<=65 else 15)
    if len(refs5)==2:
        g='DH';f='5%s-D_%s-H.jpg'%tuple(refs5);refs=['5'+x for x in refs5]
        zD=[x for x in z if x<=39];zH=[x for x in z if x>=40];tt=' / '.join(x for x in(tstr(zD),tstr(zH)) if x)
        lab='5%s-D/%s  %s-H/%s'%(refs5[0],tstr(zD).lower(),refs5[1],tstr(zH).lower());refl='%s / %s'%tuple(refs)
    else:
        g='D' if max(z)<=39 else 'H';code='5'+refs5[0];f='%s-%s.jpg'%(code,g);refs=[code];tt=tstr(z);lab='%s-%s/%s'%(code,g,tt.lower());refl=code
    assert f not in byf,f
    src='/tmp/fym/'+p[0];fn='%03d_%s'%(len(caps)+1,f)
    make(src,lab,SC+fn,1080,1350,0)
    sn,si=slot();e=dict(f=f,b='B5',n=name,r=refs,t=tt,c=col,z=z,g=g,m=mar,s=sn,i=si,u=u,d='03/12')
    if cj:e['x']=1
    make(src,lab,'p/'+f,640,800,0);new.append(e);byf[f]=e
    cap='*%s* Ref _%s_\n*$%d.000*\n*%s*\n~%s~'%(name,refl,Pb,tt,col)
    if cj:cap+='\n📦 _$%d.000 por caja_'%cj
    caps.append(dict(f=f,fn=fn,cap=cap,cj=cj,g=g,n=len(refs),lista=lista,ref=refl))
D+=new
TW,TH=420,525
for sn in sorted({e['s'] for e in new}):
    sh=Image.new('RGB',(4*TW,3*TH),'white')
    for d in D:
        if d['s']==sn:
            im=Image.open('p/'+d['f']).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);i=d['i'];sh.paste(im,((i%4)*TW+(TW-im.width)//2,(i//4)*TH+(TH-im.height)//2))
    sh.save('s/%03d.jpg'%sn,quality=66,optimize=True)
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(caps,open('/tmp/w2/caps_b5_0312.json','w'),ensure_ascii=False)
print('nuevas',len(new),'cajas',sum(1 for c in caps if c['cj']),'reposts',rep)
for c in caps:print(c['fn'],'|',c['cap'].replace('\n',' / '))
