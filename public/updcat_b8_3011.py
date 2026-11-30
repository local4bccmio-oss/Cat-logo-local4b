import re,json,os
exec(open('updcat_b3b4b5_2211.py').read().split("os.chdir")[0])
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
rows=json.load(open('/tmp/w/b8_3011.json'));b8={}
for d in D:
    if d['b']=='B8':
        for r in d['r']:b8.setdefault(r,[]).append(d)
def zs(txt):
    t=re.search(r'(?:DISPONIBLES|ᴅɪsᴘᴏɴɪʙʟᴇs|TALLAS):?[^\d]*([\d/]+)',txt) or re.findall(r'(?:DISPONIBLES|ᴅɪsᴘᴏɴɪʙʟᴇs)[^\d]*([\d/]+)',txt)
    return [int(x) for x in re.findall(r'\d\d',re.findall(r'(?:DISPONIBLES|ᴅɪsᴘᴏɴɪʙʟᴇs|TALLAS)[^0-9]*([\d/]+)',txt)[-1])]
OUT='/mnt/user-data/uploads/n30h';os.makedirs(OUT,exist_ok=True);caps=[];new=[];nrep=0;seen=set()
for r in rows:
    cod=r['cod'];z=zs(r['txt']);ks=cod.split('-')
    ex=[d for k in ks for d in b8.get(k,[])]
    if ex:
        done=set()
        for d in ex:
            if d['f'] in done:continue
            done.add(d['f']);d['d']=r['d'];d.pop('a',None);d.pop('h',None)
            if len(ks)==1:d['z']=z;d['t']=tstr(z)
            else:
                dz=[n for n in z if n<40];hz=[n for n in z if n>=40]
                if '254' in ks:d['z']=z;d['t']='-'.join('%dEUR'%n for n in z)
                else:
                    d['z']=z;d['t']=' - '.join(tstr(q) for q in (dz,hz) if q)
            nrep+=1
    else:
        name='Louis Vuitton Skate';col='negro y blanco'
        g='D';t=tstr(z);f='8%s-%s.jpg'%(cod,g);lab='8%s-%s/%s'%(cod,g,t.lower());src='/tmp/w/n30/z5/'+r['f']
        sn,si=slot();e=dict(f=f,b='B8',n=name,r=[cod],t=t,c=col,z=z,g=g,m='Louis Vuitton',s=sn,i=si,u=u,d=r['d']);new.append(e);byf[f]=e
        make(src,lab,'p/'+f,640,800,0);fn='%02d_%s'%(len(caps)+1,f);make(src,lab,OUT+'/'+fn,1080,1350,0)
        caps.append(dict(f=f,fn=fn,cap='*%s* Ref _8%s_\n*$%d.000*\n*%s*\n~%s~'%(name,cod,r['p']+5,t,col)))
D+=new
TW,TH=420,525
for sn in sorted({e['s'] for e in new}):
    sh=Image.new('RGB',(4*TW,3*TH),'white')
    for d in D:
        if d['s']==sn:
            im=Image.open('p/'+d['f']).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);i=d['i'];sh.paste(im,((i%4)*TW+(TW-im.width)//2,(i//4)*TH+(TH-im.height)//2))
    sh.save('s/%03d.jpg'%sn,quality=66,optimize=True)
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(caps,open('/tmp/w/caps_b8_3011.json','w'),ensure_ascii=False)
print('nuevas',len(new),'reposts',nrep)
for c in caps:print(c['fn'],'|',c['cap'].replace('\n',' / '))
