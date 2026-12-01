import re,json,os,datetime as dt
exec(open('updcat_b3b4b5_2211.py').read().split("os.chdir")[0])
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
def pub(L):
    C=L-10 if L>50 else L
    return C+20 if C<=65 else C+15
posts=json.load(open('/tmp/w/b3_3011n.json'))
have={d['r'][0]:d for d in D if d['b']=='B3'}
nrep=0;caps=[];newn=0
for p in posts:
    c=p['cod'];k='3'+c
    if k in have:
        d=have[k];d['d']='30/11';d.pop('a',None);d.pop('h',None)
        if 'CAJA' in p['b'].upper():d['x']=1
        nrep+=1
    else:
        name,col='Nike For One','azul y blanco';f='31773-H.jpg';z=[40,41,42,43,44];t=tstr(z)
        lab='%s/%s'%(f[:-4],t.lower());src='/tmp/b3x/'+p['f']
        sn,si=slot()
        e=dict(f=f,b='B3',n=name,r=['31773'],t=t,c=col,z=z,g='H',m='Nike',s=sn,i=si,u=u,d='30/11',x=1)
        make(src,lab,'p/'+f,640,800,0);D.append(e);byf[f]=e;newn+=1
        make(src,lab,'/tmp/w/sc30/'+'01_'+f,1080,1350,0)
        caps.append(dict(f=f,fn='01_'+f,cap='*%s* Ref _31773_\n*$%d.000*\n*%s*\n~%s~\n📦 _$45.000 por caja_'%(name,pub(55),t,col),caja=45,g='H',cod=c))
        have[k]=e
AG=dt.date(2026,11,26);na=0
for d in D:
    if d['b']=='B3' and d.get('d') and not d.get('a'):
        q=dt.date(2026,int(d['d'][3:5]),int(d['d'][:2]))
        if q<=AG or len(d['z'])<=3:d['a']=1;na+=1
TW,TH=420,525
for sn in sorted({byf[c['f']]['s'] for c in caps}):
    sh=Image.new('RGB',(4*TW,3*TH),'white')
    for d in D:
        if d['s']==sn:
            im=Image.open('p/'+d['f']).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);i=d['i'];sh.paste(im,((i%4)*TW+(TW-im.width)//2,(i//4)*TH+(TH-im.height)//2))
    sh.save('s/%03d.jpg'%sn,quality=66,optimize=True)
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(caps,open('/tmp/w/caps_b3_3011n.json','w'),ensure_ascii=False)
print('nuevas',newn,'reposts',nrep,'agotado',na)
for c in caps:print(c['cap'].replace('\n',' / '))
