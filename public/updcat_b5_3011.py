import re,json,os,sys
exec(open('updcat_b3b4b5_2211.py').read().split("os.chdir")[0])
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
SC='/tmp/w/send_b5_3011/'
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
SP=json.load(open('/tmp/w/b5_split_30.json'));N=SP['new']
# (nombre, marca, color) por indice de N
G=lambda n,m,c,idx:[(n,m,c[i]) for i in idx]
INF={}
def put(rng,name,m,cols):
    for i,c in zip(rng,cols):INF[i]=(name,m,c)
put(range(0,5),'Nike Mind 001','Nike',['negro y naranja','verde azulado y naranja','gris claro y naranja','crema y naranja','blanco y naranja'])
put(range(5,7),'Nike Mind 002','Nike',['gris claro y blanco','crema y naranja'])
put([7],'Adidas Supermagna','Adidas',['gris claro y blanco'])
put([8],'Valentino Plataforma','Otras',['blanco'])
put([9],'Nike Disrupt','Nike',['blanco y gris'])
put(range(10,13),'Nike Blazer Book','Nike',['naranja','azul oscuro','lila y gris'])
put(range(13,15),'Globe','Globe',['café','negro y gris'])
put([15],'Nike Blazer Plataforma Brillos','Nike',['blanco y negro'])
put([16],'Nike Blazer Plataforma','Nike',['blanco y negro'])
put([17],'Nike AF1','Nike',['azul cielo y blanco'])
put([18],'Reebok GL6000','Reebok',['beige y rosado'])
put(range(19,32),'Nike Zoom','Nike',['negro y rojo','negro y plateado','gris y blanco','blanco y azul grisáceo','negro y rosado','azul oscuro y azul claro','negro y gris','negro, naranja y lila','negro, azul claro y rosado','negro y rosado','azul oscuro y fucsia','negro, verde menta y lila','gris, rosado y celeste'])
put(range(32,34),'Nike Journey','Nike',['blanco y celeste','negro'])
put(range(34,37),'Nike Zegama Lake','Nike',['verde grisáceo y azul','blanco y naranja','blanco, azul y amarillo'])
put(range(37,40),'Nike Invincible','Nike',['blanco, verde menta y rosado','negro, blanco y gris','negro y naranja'])
put(range(40,42),'DC Shoes','DC',['beige y café','verde oliva'])
put(range(42,45),'Jordan Retro 1 Low','Jordan',['plateado','beige y negro','blanco y gris azulado'])
put(range(45,47),'On Cloud','On Cloud',['gris, verde menta y blanco','gris y azul'])
put([47],'Le Coq Sportif','Le Coq Sportif',['negro y gris'])
put([48],'Diesel','Otras',['negro'])
put(range(49,51),'Nike Kyrie 3','Nike',['blanco y plateado','gris y negro'])
put([51],'Adidas Samba Plataforma','Adidas',['blanco, gris y goma'])
put(range(52,56),'Nike Vomero 18','Nike',['blanco, rosado y amarillo','blanco y turquesa','blanco y fucsia','rosado claro y fucsia'])
put(range(56,59),'Adidas Bounce','Adidas',['negro y gris','negro y rosado palo','rosado claro y morado'])
put(range(59,63),'Tommy Hilfiger','Tommy Hilfiger',['negro y rosado coral','negro y beige','negro','negro, blanco y gris'])
put(range(63,65),'Chanel','Otras',['plateado','beige, rosado y celeste'])
put(range(65,71),'Hugo Boss','Hugo Boss',['blanco y café','negro y blanco','negro','beige, gris y negro','negro y goma','negro'])
put(range(71,76),'Jordan Retro 5','Jordan',['negro y plateado','blanco, rojo y negro','gris y negro','azul claro y negro','negro'])
put(range(76,81),'Calvin Klein Jeans','Calvin Klein',['negro y rosado coral','negro','negro y goma','negro y blanco','blanco y negro'])
put(range(81,84),'Saucony','Saucony',['plateado y negro','gris, blanco y azul','gris, negro y rojo'])
put(range(84,86),'Armani Exchange','Otras',['negro y gris','negro y rosado coral'])
put(range(86,90),'Skechers Slip Max','Skechers',['negro y blanco','blanco','negro y gris','azul claro y gris'])
put(range(90,94),'Nike Air Max','Nike',['beige y café','negro y blanco','gris, blanco y negro','negro y rojo'])
put(range(94,97),'Nike SB Retro','Nike',['café y beige','verde militar','gris oscuro y negro'])
put(range(97,99),'Nike SB Florette','Nike',['blanco y negro','rosado y blanco'])
put(range(99,103),'Adidas Terrex','Adidas',['negro y goma','gris y negro','verde militar y crema','beige y blanco'])
put(range(103,108),'Nike V5R','Nike',['gris y blanco','blanco, gris y azul oscuro','plateado y blanco','blanco','blanco, plateado y crema'])
put(range(108,113),'Adidas Court','Adidas',['blanco y negro','negro','blanco, vinotinto y azul','blanco y verde','blanco y rosado'])
put(range(113,116),'Adidas Supernova Rise 5','Adidas',['gris y verde claro','negro y gris','blanco, gris y celeste'])
put(range(116,119),'New Balance 574','New Balance',['crema, beige y blanco','gris y blanco','gris claro y vinotinto'])
put(range(119,122),'Nike Air Max 2026','Nike',['negro y rojo','azul, blanco y negro','negro'])
put(range(122,126),'Adidas Adizero','Adidas',['beige y gris','gris oscuro y negro','blanco, gris y negro','negro, blanco y gris'])
put([126],'Nike AF1 1.1','Nike',['blanco'])
put(range(127,140),'Adidas Adistar','Adidas',['verde militar y blanco','café y gris','azul oscuro y gris','blanco y negro','negro y blanco','turquesa, verde menta y gris','negro y blanco','blanco, verde limón y gris','azul claro y blanco','blanco, lila y amarillo','lila','rosado palo','blanco y crema'])
assert len(INF)==len(N)==140,(len(INF),len(N))
def psz(s):
    s=re.sub(r'(?i)euro','',s).replace('43144','43-44').strip();z=[]
    for tk in s.split('-'):
        m=re.match(r'\s*(\d+)\s*al\s*(\d+)',tk)
        if m:z+=list(range(int(m[1]),int(m[2])+1))
        else:z.append(int(re.match(r'\s*(\d+)',tk)[1]))
    return sorted(set(z))
os.makedirs(SC,exist_ok=True);caps=[];new=[]
for k,r in enumerate(N):
    refs5=r['refs'];name,mar,col=INF[k];z=psz(r['tl'].split('\n')[0].split('👱')[0].split('🧔')[0]);lista=r['p'];cost=lista-10;P=cost+(20 if cost<=65 else 15)
    if len(refs5)==2:
        g='DH';f='5%s-D_%s-H.jpg'%tuple(refs5);refs=['5'+x for x in refs5]
        zD=[n for n in z if n<=39];zH=[n for n in z if n>=40];t=' / '.join(x for x in(tstr(zD),tstr(zH)) if x)
        lab='5%s-D/%s  %s-H/%s'%(refs5[0],tstr(zD).lower(),refs5[1],tstr(zH).lower());refl='%s / %s'%tuple(refs)
    else:
        g='D' if max(z)<=39 else 'H';code='5'+refs5[0];f='%s-%s.jpg'%(code,g);refs=[code];t=tstr(z);lab='%s-%s/%s'%(code,g,t.lower());refl=code
    assert f not in byf,f
    src='/tmp/w/b5_30/'+r['f'];fn='%03d_%s'%(len(caps)+1,f)
    make(src,lab,SC+fn,1080,1350,0)
    sn,si=slot();e=dict(f=f,b='B5',n=name,r=refs,t=t,c=col,z=z,g=g,m=mar,s=sn,i=si,u=u,d=r['d'])
    if r['cj']:e['x']=1
    make(src,lab,'p/'+f,640,800,0);new.append(e);byf[f]=e
    cap='*%s* Ref _%s_\n*$%d.000*\n*%s*\n~%s~'%(name,refl,P,t,col)
    if r['cj']:cap+='\n📦 _$%d.000 por caja_'%r['cj']
    if r['promo']:cap+='\n❌ _No cambio, no garantía_'
    caps.append(dict(f=f,fn=fn,cap=cap,cj=r['cj'],g=g,n=len(refs)))
def dkey(s):return (int(s[3:5]),int(s[:2]))
nrep=0
for rr in SP['rep']:
    tg=rr['ex'] or ([ '5'+rr['dupof'] ] if False else [])
    if rr.get('dupof'):
        refs5=rr['refs'];tg=[('5%s-D_%s-H.jpg'%tuple(refs5)) if len(refs5)==2 else None]
        tg=[x for x in byf if byf[x]['b']=='B5' and byf[x]['r']==['5'+x2 for x2 in refs5]]
    for fx in tg:
        e=byf.get(fx)
        if e and (not e.get('d') or dkey(rr['d'])>dkey(e['d'])):e['d']=rr['d']
        if e:e.pop('a',None);nrep+=1
D+=new
TW,TH=420,525
for sn in sorted({e['s'] for e in new}):
    sh=Image.new('RGB',(4*TW,3*TH),'white')
    for d in D:
        if d['s']==sn:
            im=Image.open('p/'+d['f']).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);i=d['i'];sh.paste(im,((i%4)*TW+(TW-im.width)//2,(i//4)*TH+(TH-im.height)//2))
    sh.save('s/%03d.jpg'%sn,quality=66,optimize=True)
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(caps,open('/tmp/w/caps_b5_3011.json','w'),ensure_ascii=False)
print('nuevas',len(new),'cajas',sum(1 for c in caps if c['cj']),'reposts',nrep)
for c in caps:print(c['fn'],'|',c['cap'].replace('\n',' / '))
