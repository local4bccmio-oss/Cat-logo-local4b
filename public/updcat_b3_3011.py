import re,json,os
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
rows=json.load(open('/tmp/w/b3_3011_rows.json'));NEW=json.load(open('/tmp/w/b3_3011_new.json'))
INFO={'2499':('Reebok Club','blanco y verde'),'3074':('Reebok Litewalk','crema'),'3071':('Reebok Litewalk','blanco y lila'),'3073':('Reebok Litewalk','negro y azul'),'3069':('Adidas Response','negro y blanco'),'3063':('Adidas Response','negro y blanco'),'3062':('Adidas Response','azul marino y blanco'),'3051':('Reebok Litewalk','negro'),'3052':('Reebok Litewalk','blanco y negro'),'3053':('Reebok Litewalk','negro'),'3057':('Lacoste Evo','azul marino y blanco'),'3056':('Lacoste Evo','beige y blanco'),'3066':('Lacoste Evo','gris y azul'),'3060':('Hugo Boss Kay','café claro'),'3059':('Hugo Boss Kay','azul marino y gris'),'3058':('Hugo Boss Viston','azul grisáceo y crema'),'3061':('Hugo Boss Viston','negro y suela miel'),'3065':('Adidas Country','blanco y azul marino'),'3064':('Adidas Country','blanco y negro'),'3077':('Skechers Max Run','azul marino y blanco'),'3054':('Skechers Max Run','blanco'),'3055':('Skechers Max Run','negro'),'3068':('Nike Trail Wildhorse','gris y verde neón'),'3072':('Nike Trail Wildhorse','rosado y naranja'),'3076':('Jordan Retro 1','azul marino y blanco'),'3075':('Jordan Retro 1','crema y gris'),'3080':('New Balance 9060 Kids','rosado y fucsia'),'3083':('New Balance 9060 Kids','blanco, azul marino y rojo'),'3081':('New Balance 9060 Kids','blanco, lila y naranja'),'3079':('New Balance 9060 Kids','azul y amarillo'),'3082':('Nike Skate Kids','crema y gris'),'3078':('Nike P6000 Kids','negro y verde neón'),'3050':('Puma California','negro y blanco'),'1770':('Puma Suede XL','blanco')}
latest={}
for r in rows:latest[r['cod']]=r['d']   # rows en orden cronológico
OUT='/mnt/user-data/uploads/n30f';os.makedirs(OUT,exist_ok=True);caps=[];nn=0;nrep=0;sinfoto=[]
newcod={r['cod'] for r in NEW}
for r in NEW:
    c=r['cod']
    if not r['photos']:sinfoto.append(c);continue
    name,col=INFO[c];txt=r['txt'].upper()
    kid='KIDS' in name.upper()
    if kid:g='N';z=list(range(28,36))
    elif 'DAMA' in txt:g='D';z=[36,37,38,39]
    else:g='H';z=[40,41,42,43,44]
    t=tstr(z) if not kid else '28EUR al 35EUR';f='3%s-%s.jpg'%(c,g)
    lab='%s/%s'%(f[:-4],t.lower());src='/tmp/w/n30/z1/'+r['photos'][0]
    sn,si=slot();m=name.split()[0]
    e=dict(f=f,b='B3',n=name,r=['3'+c],t=t,c=col,z=z,g=g,m=m,s=sn,i=si,u=u,d=latest[c],x=1 if r['caja'] else None)
    if e['x'] is None:e.pop('x')
    make(src,lab,'p/'+f,640,800,0);D.append(e);byf[f]=e;nn+=1
    P=pub(r['p']) if r['p'] else None
    fn='%02d_%s'%(len(caps)+1,f);make(src,lab,OUT+'/'+fn,1080,1350,0)
    cap='*%s* Ref _3%s_\n*$%d.000*\n*%s*\n~%s~'%(name,c,P,t,col)
    if r['caja']:cap+='\n📦 _$%d.000 por caja_'%r['caja']
    caps.append(dict(f=f,fn=fn,cap=cap,caja=r['caja'],g=g,cod=c))
# reposts
for r in rows:
    c=r['cod']
    if c in newcod:continue
    for d in D:
        if d['b']=='B3' and d['r']==['3'+c]:
            if d.get('d')!=latest[c]:
                d['d']=latest[c];nrep+=1
            d.pop('a',None);d.pop('h',None)
            if r['caja']:d['x']=1
            if r['sz'] and d['g']=='N':
                z=list(range(r['sz'][0],r['sz'][1]+1));d['z']=z;d['t']=tstr(z) if False else '%dEUR al %dEUR'%(z[0],z[-1])
import datetime as dt
AG=dt.date(2026,11,26);na=0
for d in D:
    if d['b']=='B3' and d.get('d') and not d.get('a') and d['f'] not in{c['f'] for c in caps}:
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
json.dump(caps,open('/tmp/w/caps_b3_3011.json','w'),ensure_ascii=False)
print('nuevas',nn,'sin foto',sinfoto,'reposts fecha',nrep,'agotado nuevos',na)
for c in caps:print(c['fn'],'|',c['cap'].replace('\n',' / '))
