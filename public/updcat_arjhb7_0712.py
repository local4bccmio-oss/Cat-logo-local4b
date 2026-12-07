import re,json,os,sys
exec(open('updcat_arjh_2211.py').read().split("h=open('index.html'")[0])
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
u=int(max(d.get('u',0) for d in D))+1
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
OUT='/tmp/out/NEW7/';os.makedirs(OUT,exist_ok=True)
A='/tmp/z7/b83a5932/IMG-';J='/tmp/z7/6f1b1c72/IMG-';B='/tmp/z7/9edf0d11/IMG-'
T39='36EUR al 39EUR';H44='40EUR al 44EUR';TU='\n🎒 _Incluye tula_'
# (f,src,n,ref,t,c,z,g,m,price,extra,tag)
rows=[]
AR=[(92,'20261201-WA4336','Sandalia Dior','blanco crema',90),(93,'20261201-WA5540','Sandalia Hermes','café',90),
(94,'20261124-WA5867','Sandalia Hermes','negro',90),(95,'20261129-WA1229','Sandalia Hermes','negro',55),
(96,'20261126-WA5591','Sandalia Dior','jean azul',90),(97,'20261129-WA1236','Sandalia Chanel','beige',90),
(98,'20261129-WA1228','Sandalia Hermes','blanco',55),(99,'20261205-WA2007','Sandalia Chanel','negro acolchado',90),
(100,'20261205-WA3056','Sandalia Dior','café',55)]
for n_,s,nm,c,p in AR:
    rows.append(dict(f='Arg%d-D.jpg'%n_,src=A+s+'.jpg',n=nm,ref='Arg%d'%n_,t=T39,c=c,z=[36,37,38,39],g='D',m=nm.split()[1],price=p,extra='',b='AR',lab='Arg%d-D/36eur al 39eur'%n_))
rows.append(dict(f='Joh-H_11_monastery.jpg',src=J+'20261206-WA1777.jpg',n='Monastery',ref='Joh-H',t=H44,c='negro suela roja',z=[40,41,42,43,44],g='H',m='Monastery',price=95,extra=TU,b='JH',lab='Joh-H/40eur al 44eur'))
rows.append(dict(f='Joh-D_20_clemont.jpg',src=J+'20261206-WA1797.jpg',n='Clemont',ref='Joh-D',t=T39,c='negro charol suela roja',z=[36,37,38,39],g='D',m='Clemont',price=95,extra=TU,b='JH',lab='Joh-D/36eur al 39eur'))
rows.append(dict(f='77153-DH.jpg',src=B+'20261204-WA7153.jpg',n='Nike AF1',ref='77153',t='36EUR al 39EUR / 40EUR al 44EUR',c='blanco',z=[36,37,38,39,40,41,42,43,44],g='DH',m='Nike',price=90,extra='',b='B7',lab='77153-DH/36eur al 44eur'))
items=[];new=[];ims={}
for i,r in enumerate(rows,1):
    s_,i_=slot()
    d=dict(f=r['f'],b=r['b'],n=r['n'],r=[r['ref']],t=r['t'],c=r['c'],z=r['z'],g=r['g'],m=r['m'],d='6/12',s=s_,i=i_,u=u)
    make(r['src'],r['lab'],'p/'+r['f'],640,800);ims.setdefault(s_,{})[i_]=Image.open('p/'+r['f'])
    fn='%03d_%s'%(i,r['f']);make(r['src'],r['lab'],OUT+fn,1080,1350)
    cap='*%s* Ref _%s_\n*$%d.000*\n*%s*\n~%s~%s'%(r['n'],r['ref'],r['price'],r['t'],r['c'],r['extra'])
    items.append(dict(file=fn,cap=cap));new.append(d)
for sn,mp in ims.items():
    p='s/%03d.jpg'%sn
    sh=Image.open(p).convert('RGB') if os.path.exists(p) else Image.new('RGB',(4*420,3*525),'white')
    for i,im in mp.items():
        t=im.copy();t.thumbnail((420,525),Image.LANCZOS);sh.paste(t,((i%4)*420+(420-t.width)//2,(i//4)*525+(525-t.height)//2))
    sh.save(p,quality=66,optimize=True)
D+=new
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(items,open(OUT+'items.json','w'),ensure_ascii=False)
print(len(new));[print(x['file'],'|',x['cap'].replace('\n',' / ')) for x in items]
