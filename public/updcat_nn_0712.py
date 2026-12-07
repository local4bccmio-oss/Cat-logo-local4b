import re,json,os
exec(open('updcat_arjh_2211.py').read().split("h=open('index.html'")[0])
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1])
exec(open('updcat_b3b4b5_2211.py').read().split("def tstr")[1].split("def pub")[0].join(["def tstr",""])) if False else None
def tstr(z):
    out=[];run=[]
    for n in z:
        if run and n==run[-1]+1:run.append(n)
        else:
            if run:out.append(run)
            run=[n]
    if run:out.append(run)
    return ' / '.join(('%dEUR'%r[0]) if len(r)==1 else ('%dEUR y %dEUR'%(r[0],r[1]) if len(r)==2 else '%dEUR al %dEUR'%(r[0],r[-1])) for r in out)
u=int(max(d.get('u',0) for d in D))+1
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
f=[x for x in os.listdir('/tmp/z7/nn2') if x.endswith('.txt')][0]
txt=open('/tmp/z7/nn2/'+f,encoding='utf-8').read()
cp={a:b for a,b in re.findall(r'^6/12/2026, .*? - Oruga: ‎(IMG-\d+-WA\d+\.jpg) \(archivo adjunto\)\n(.*)',txt,re.M)}
order=[x[0] for x in json.load(open('/tmp/w7/nn6.json')) if x[0] not in('IMG-20261206-WA3043.jpg','IMG-20261206-WA3042.jpg')]
COL=dict(zip(['3027','7332','3028','3029','8807','7336','3030','3031','3032','5995','5829','5826','7331','3033','3034','3035','3036','3037','3038','3039','3041','3040','3044','3045','3046','3055','3050','3047','3048','3051','3049','3052','3054','3053','3056','3057','3058','7333','5994'],
['blanco y negro','negro','negro suela roja','negro y beige','negro suela roja','negro','negro suela roja','negro azulado','negro charol','negro y rojo','negro charol suela blanca','negro suela roja','blanco','negro y rojo','negro','negro','gris y negro','negro','beige verde y rojo','gris y negro','gris verde y rojo','blanco crema','negro brillos','negro','negro','blanco','beige','blanco y beige','blanco rojo y verde','blanco','blanco y dorado','azul y gris','negro','blanco y gris','negro y blanco','negro','beige y dorado','negro y rojo','negro']))
NM={'PRADA':'Prada','HUGO BOSS':'Hugo Boss','CLEMONT':'Clemont','MONASTERY':'Monastery','COACH':'Coach','GUCCI':'Gucci','DIOR':'Dior','MIU MIU':'Miu Miu','KARL':'Karl','KARl':'Karl','CK':'Calvin Klein','LV':'Louis Vuitton'}
items=[];sendi=[];new=[];ims={}
OUT='/tmp/out/NN7/';os.makedirs(OUT,exist_ok=True)
k=0
for img in order:
    cap=cp[img];code=img[-8:-4];l1=cap.split('\n')[0]
    m=re.search(r'\*(SANDALIA )?(.*?) (DAMA|HOMBRE)( y DAMA)?\*',l1.replace('**','*'),re.I)
    sand=bool(re.match(r'\*SANDALIA',l1));base=re.sub(r'\s+',' ',m[2]).strip().upper() if m else ''
    brand=NM.get(m[2].strip()) or NM.get(m[2].strip().upper(),m[2].title())
    name=('Sandalia ' if sand else '')+brand
    g='DH' if 'Y DAMA' in l1.upper() else ('D' if 'DAMA' in l1.upper() else 'H')
    z=[int(x) for x in re.search(r'TALLAS\s*([\d\s]+)\*',cap)[1].split()]
    lista=int(re.search(r'\$(\d+)\.000',cap)[1]);venta=lista+10
    t=tstr(z);full=(g=='D' and z==[36,37,38,39]) or (g=='H' and z==[40,41,42,43,44]) or (g=='DH' and z==list(range(36,45)))
    ref='Fr01-'+g
    s_,i_=slot()
    f_='6dic_%02d_%s.jpg'%(k+1,ref);k+=1
    d=dict(f=f_,b='NN',n=name,r=[ref],t=t,c=COL[code],z=z,g=g,m=brand,d='6/12',s=s_,i=i_,u=u)
    if not full:d['a']=1
    lab='%s/%s'%(ref,t.lower())
    src='/tmp/z7/nn2/'+img
    make(src,lab,'p/'+f_,640,800);ims.setdefault(s_,{})[i_]=Image.open('p/'+f_);new.append(d)
    if full:
        fn='%03d_%s'%(len(sendi)+1,f_);make(src,lab,OUT+fn,1080,1350)
        sendi.append(dict(file=fn,cap='*%s* Ref _%s_\n*$%d.000*\n*%s*\n~%s~'%(name,ref,venta,t,COL[code])))
    else:print('INCOMPLETA (no se envía):',name,t,venta)
for sn,mp in ims.items():
    p='s/%03d.jpg'%sn
    sh=Image.open(p).convert('RGB') if os.path.exists(p) else Image.new('RGB',(4*420,3*525),'white')
    for i,im in mp.items():
        t_=im.copy();t_.thumbnail((420,525),Image.LANCZOS);sh.paste(t_,((i%4)*420+(420-t_.width)//2,(i//4)*525+(525-t_.height)//2))
    sh.save(p,quality=66,optimize=True)
D+=new
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(sendi,open(OUT+'items.json','w'),ensure_ascii=False)
print(len(new),'catálogo;',len(sendi),'a enviar')
for x in sendi:print(x['file'],'|',x['cap'].replace('\n',' / '))
