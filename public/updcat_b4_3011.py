import re,json,os,sys,datetime as dt
exec(open('/home/claude/cat-logo-local4b/public/updcat_b3b4b5_2211.py').read().split("os.chdir")[0])
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
SC='/mnt/user-data/uploads/n30g/'
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
def mk(n):
    l=n.lower()
    for k,b in(('on cloud','On Cloud'),('skechers','Skechers'),('under armour','Under Armour'),('puma','Puma'),('le coq','Le Coq Sportif'),('new balance','New Balance'),('nike','Nike'),('adidas','Adidas')):
        if k in l:return b
    return 'Otras'
NM={'5008':('Nike P6000','plateado y blanco'),'5515':('Nike P6000','rosado y café'),'6012':('Bape Star Low','negro y blanco'),'4656':('Bape Star','negro y blanco'),'6315':('Vans Upland','lila y crema'),'4130':('Adidas Campus Benito','crema y gris'),'4269':('Adidas Forum Bad','blanco y gris'),'5891':('Adidas SL 72','negro, blanco y azul'),'4493':('Adidas Samba','verde menta y blanco'),'6390':('Adidas SL 72','beige y café'),'5889':('Adidas SL 72','negro, blanco y verde'),'5893':('Adidas SL 72','café y mostaza'),'4112':('Adidas Superstar','crema y negro'),'2751':('Adidas Swift','negro y blanco'),'5571':('Adidas Terrex','crema y verde oliva'),'5570':('Adidas Terrex','negro'),'5528':('Adizero Evo SL','blanco y negro'),'5707':('Hugo Boss','negro'),'5630':('Hugo Boss','beige y crema'),'4514':('Hugo Boss','gris oscuro')}
new=[];caps=[];os.makedirs(SC,exist_ok=True)
def addnew(e,src,lab,crop,cap):
    sn,si=slot();e.update(s=sn,i=si,u=u);assert e['f'] not in byf,e['f']
    make(src,lab,'p/'+e['f'],640,800,crop);k=len(caps)+1
    make(src,lab,SC+'%02d_%s'%(k,e['f']),1080,1350,crop)
    caps.append(dict(f=e['f'],fn='%02d_%s'%(k,e['f']),cap=cap));new.append(e);byf[e['f']]=e
def dd(s):return s[:5]
def upd(d,date,z,caja_flag):
    d['d']=date;d.pop('a',None);d.pop('h',None)
    if caja_flag:d['x']=1
    else:d.pop('x',None)
    if z and len(d['r'])==1:
        zz=[n for n in z if n<=39] if d['g']=='D' else ([n for n in z if n>=40] if d['g']=='H' else z)
        if zz and zz!=d['z']:d['z']=zz;d['t']=tstr(zz)
B4=json.load(open('/tmp/w/b4_3011.json'));rep=0;seen=set()
for x in B4:
    if x['ex']:
        for f in x['ex']:upd(byf[f],dd(x['h']),x['z'],x['caja']);rep+=1
for x in B4:
    if x['ex'] or not x['ref']:continue
    ref=x['ref'];
    if ref in seen:continue
    seen.add(ref);z=x['z'];lista=x['price'];cost=lista if lista<=50 else lista-10;P=pub(cost);n,col=NM[ref]
    g='N' if max(z)<=35 else ('D' if max(z)<=39 else 'H');code='4'+ref;mixed=(g=='H' and min(z)<40);gg='DH' if mixed else g
    if mixed:g='D'
    f='%s-%s.jpg'%(code,gg);t=tstr(z);lab='%s-%s/%s'%(code,gg,t.lower())
    e=dict(f=f,b='B4',n=n,r=[code],t=t,c=col,z=z,g=g,m=mk(n),d=dd(x['h']))
    if x['caja']:e['x']=1
    cap='*%s* Ref _%s_\n*$%d.000*\n*%s*\n~%s~'%(n,code,P,t,col)
    if x['promo']:cap+='\n❌ _No cambio, no garantía_'
    addnew(e,'/tmp/w/n30/z0/'+x['f'],lab,0.125,cap)
AG=dt.date(2026,11,25);na=0
for d in D+new:
    if d['b'] in('B3','B4') and d.get('d') and not d.get('a'):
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
json.dump(caps,open('/tmp/w/caps_b4_3011.json','w'),ensure_ascii=False)
print('nuevas',len(new),'repostes',rep,'agotado',na)
for c in caps:print(c['fn'],'|',c['cap'].replace('\n',' / '))
