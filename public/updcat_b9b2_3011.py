import re,json,os,datetime as dt
src=open('updcat_b9b2_2511.py').read()
exec(src.split("os.chdir")[0])
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
OUT='/mnt/user-data/uploads/n30d';os.makedirs(OUT,exist_ok=True)
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
def price(L):return L+10 if L-10<=65 else L+5
def ts(z):
    if len(z)==1:return '%dEUR'%z[0]
    if z==list(range(z[0],z[-1]+1)):return '%dEUR al %dEUR'%(z[0],z[-1])
    return ' '.join('%dEUR'%x for x in z)
INFO={('B9','1149'):('Nike Trail','azul y azul rey'),('B9','1147'):('Nike Air Max','blanco y rosado'),('B9','1148'):('Nike Air Max','lila y blanco'),('B9','1151'):('Nike Gore','beige y blanco'),('B9','1146'):('Nike Air Max','café claro y crema'),('B9','1145'):('Nike Air Max','negro y blanco'),('B9','1056'):('Nike Zoom','blanco y rosado'),('B9','1096'):('Nike Zoom','lila y blanco'),('B9','1029'):('Nike Zoom','gris oscuro y blanco'),('B9','1053'):('Adidas Campus','negro y blanco'),('B9','1152'):('Nike Zoom','azul marino y azul rey'),('B9','1154'):('Hugo Boss','beige, blanco y café'),('B9','609'):('Hugo Boss','negro'),('B9','605'):('Hugo Boss','negro'),('B9','606'):('Hugo Boss','negro y blanco'),('B9','687'):('Le Coq','negro y rojo'),('B9','804'):('New Balance 9060','beige y café'),('B9','30'):('New Balance 9060','blanco y gris'),('B9','1155'):('New Balance 9060','beige y café'),('B9','931'):('Adidas Superstar','crema y rojo'),
('B2','1146'):('Adidas Supernova','gris y blanco'),('B2','722'):('Nike Metcon','negro y blanco'),('B2','632'):('Adidas','negro, blanco y menta'),('B2','1131'):('Adidas','negro y blanco'),('B2','1044'):('DC Shoes','negro y gris'),('B2','1049'):('Jordan','rojo'),('B2','1159'):('Adidas','lila y blanco'),('B2','853'):('Jordan','negro y blanco'),('B2','1037'):('Adidas','rosado y dorado'),('B2','145'):('Adidas','rojo y negro'),('B2','1120'):('On Cloud','negro y blanco'),('B2','1063'):('On Cloud','negro y blanco'),('B2','1136'):('Nike','negro y naranja'),('B2','1234'):('Adidas','blanco y negro'),('B2','1070'):('Adidas','negro y blanco'),('B2','860'):('New Balance','gris y lila'),('B2','775'):('New Balance','crema'),('B2','375'):('New Balance','beige y blanco'),('B2','1232'):('Nike','blanco y beige'),('B2','1233'):('Boss','café claro'),('B2','917'):('Skechers','rojo y negro'),('B2','1235'):('On Cloud','rosado'),('B2','1157'):('Adidas','azul marino y blanco'),('B2','312'):('Adidas','negro y blanco'),('B2','1055'):('DC Shoes','blanco y negro'),('B2','797'):('Le Coq','negro'),('B2','763'):('Le Coq','negro, blanco y rojo'),('B2','1128'):('Nike','blanco')}
RW=json.load(open('/tmp/w/rows_b2b9_3011.json'))
SZ={(r['bod'],r['cod']):r['sz'] for r in RW if r.get('sz')}
REP={}
for bb in json.load(open('/tmp/w/z34.json')).values():
    for f_,dy in bb['rep']:REP[f_]=dy
R=[dict(bod=x['bod'],c=x['cod'],g=x['g'],L=x['p'],dir=x['dir'],f=x['f'],day=x['day']) for x in RW if not(x['bod']=='B9' and x['cod']=='11452')]
for r in R:r['fn']=('M2' if r['bod']=='B2' else 'A9')+r['c']+'-'+r['g']+'.jpg'
R.sort(key=lambda r:(r['bod']!='B9',));new=[];caps=[];nrep=0
for r in R:
    bod=r['bod'];pre='2' if bod=='B2' else '9';mark='M2' if bod=='B2' else 'A9';c=r['c'];g=r['g'];fn=r['fn'];P=price(r['L'])
    src_='/tmp/w/%s/%s'%(r['dir'],r['f'])
    if fn in byf:
        d=byf[fn]
        nrep+=1
        d['d']='%02d/11'%r['day'];d.pop('a',None);d.pop('h',None);n,col,t=d['n'],d['c'],d['t']
    else:
        n,col=INFO[(bod,c)];z=SZ.get((bod,c)) or ([36,37,38,39] if g=='D' else [40,41,42,43,44]);t=ts(z)
        sn,si=slot();m=n.split()[0]
        d=dict(f=fn,b=bod,n=n,r=[pre+c],t=t,c=col,z=z,g=g,m='On Cloud' if m=='On' else m,s=sn,i=si,u=u,d='%02d/11'%r['day'])
        make(src_,'%s%s-%s/%s'%(mark,c,g,t.lower()),'p/'+fn,640,800);new.append(d);byf[fn]=d
    k=len(caps)+1;make(src_,'%s%s-%s/%s'%(mark,c,g,t.lower()),OUT+'/%02d_%s'%(k,fn),1080,1350)
    caps.append(dict(f=fn,fn='%02d_%s'%(k,fn),cap='*%s* Ref _%s%s_\n*$%d.000*\n*%s*\n~%s~'%(n,pre,c,P,t,col),bod=bod))
for f_,dy in REP.items():
    if f_ in byf:
        d=byf[f_];cur=d.get('d') or '00/00'
        if cur[3:5]<'11' or (cur[3:5]=='11' and int(cur[:2])<dy):d['d']='%02d/11'%dy
        d.pop('a',None);d.pop('h',None)
AG=dt.date(2026,11,26);na=0
for d in D+new:
    if d['b'] in('B9','B2') and d.get('d') and not d.get('a'):
        q=dt.date(2026,int(d['d'][3:5]),int(d['d'][:2]))
        if q<=AG:d['a']=1;na+=1
D+=new
TW,TH=420,525
for sn in sorted({e['s'] for e in new}):
    sh=Image.new('RGB',(4*TW,3*TH),'white')
    for d in D:
        if d['s']==sn:
            im=Image.open('p/'+d['f']).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);i=d['i'];sh.paste(im,((i%4)*TW+(TW-im.width)//2,(i//4)*TH+(TH-im.height)//2))
    sh.save('s/%03d.jpg'%sn,quality=66,optimize=True)
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(caps,open('/tmp/w/caps_30d.json','w'),ensure_ascii=False)
print('nuevas',len(new),'reposts fecha',nrep,'agotado',na,len(caps))
for c in caps:print(c['fn'],'|',c['cap'].replace('\n',' / '))
