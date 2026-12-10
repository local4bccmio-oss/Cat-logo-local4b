import re,json,os,sys,shutil
sys.path.insert(0,'/tmp');sys.path.insert(0,'/tmp/det')
from b9pad import cover3,cover_nn
from b9cover import pill
from PIL import Image,ImageFilter
exec(open('updcat_b3b4b5_2211.py').read().split("os.chdir")[0].split("def pub")[0])
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
OUT='/home/claude/send_b1_9dic';shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT);os.makedirs('/tmp/b1src',exist_ok=True)
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
N,J,A,NB,ON,P='Nike','Jordan','Adidas','New Balance','On Cloud','Puma'
raw="""5054|Nike Air Force 1|blanco y gris|Nike
5036|Nike Dunk Low|café y blanco|Nike
5035|Nike Dunk Low|blanco y amarillo|Nike
5034|Nike Dunk Low|gris y rosado|Nike
5033|Nike SB Dunk Low|verde azulado y goma|Nike
5032|Nike Dunk Low|vino y blanco|Nike
5031|Nike Dunk Low|azul cielo|Nike
5030|Nike Dunk Low|gris y blanco|Nike
5029|Nike Dunk Low|gris y blanco|Nike
5028|Nike Dunk Low|gris oscuro y blanco|Nike
5027|Nike Dunk Low|gris oscuro y blanco|Nike
4913|Nike Air Max|blanco y verde|Nike
4912|Nike|blanco y crema|Nike
4917|Nike Dunk Low|lila y blanco|Nike
4911|Nike Dunk Low|café y blanco|Nike
4876|Nike Shox R4|rosado y plateado|Nike
4863|Nike|blanco y crema|Nike
4861|Nike Shox TL|rojo|Nike
4854|Nike|gris y verde limón|Nike
4848|Nike Air Force 1|beige y blanco|Nike
4769|Nike Shox R4|azul cielo y blanco|Nike
4717|Nike Dunk Low|vino y blanco|Nike
4701|Nike Air Max 90|negro y azul|Nike
4699|Nike|blanco y plateado|Nike
4655|Nike Shox R4|negro, plateado y fucsia|Nike
4648|Nike|plateado y blanco|Nike
4584|Nike Dunk Low|rosado y blanco|Nike
4571|Nike Dunk Low|fucsia y blanco|Nike
4360|Nike Air Max 90|blanco y dorado|Nike
4180|Nike|blanco y rojo|Nike
3965|Jordan Retro 11|negro y rojo|Jordan
2049|Nike Air Max|negro y blanco|Nike
367|Nike|blanco y plateado|Nike
1394|Nike P-6000|blanco y crema|Nike
596|Nike SB Dunk Low|café y rosado|Nike
1551|Nike|blanco y negro|Nike
1824|Nike P-6000|negro|Nike
237|Nike Blazer Mid|blanco y negro|Nike
5049|Jordan Retro 11|blanco y negro|Jordan
5045|Jordan Retro 3|blanco y verde menta|Jordan
5044|Jordan Retro 3|blanco y verde menta|Jordan
5043|Jordan Retro 3|blanco y rojo|Jordan
5042|Jordan Retro 4|negro|Jordan
5040|Nike Dunk Low|café y rosado|Nike
5038|Jordan Retro 10|blanco y negro|Jordan
5037|Jordan Retro 10|negro|Jordan
4910|Jordan Retro 3|blanco y verde|Jordan
4901|Jordan Retro 11|gris claro|Jordan
4894|Jordan Retro 1 Mid|multicolor|Jordan
4893|Jordan Retro 1 Mid|multicolor|Jordan
4877|Jordan|negro|Jordan
4878|Jordan Retro 7|negro y azul|Jordan
4879|Jordan Retro 7|negro|Jordan
4873|Jordan Retro 11|gris|Jordan
4768|Jordan Retro 11 Low|negro|Jordan
4758|Jordan Retro 11|negro y azul claro|Jordan
4753|Jordan Retro 3|blanco, verde y naranja|Jordan
4551|Jordan Retro 3|blanco y verde menta|Jordan
4550|Jordan Retro 3|blanco y verde menta|Jordan
4414|Jordan Retro 5|rojo y negro|Jordan
4403|Jordan Retro 1 Off White|blanco|Jordan
4401|Jordan Retro 1|blanco y rosado|Jordan
4400|Jordan Retro 1|rojo, blanco y negro|Jordan
4314|Jordan Retro 4|blanco y rojo|Jordan
4334|Jordan|gris y negro|Jordan
4345|Jordan Retro 11 Low|negro|Jordan
4344|Jordan Retro 11 Low|blanco y azul|Jordan
4343|Jordan Retro 11 Low|blanco y azul|Jordan
3925|Jordan 1 Low|negro|Jordan
1988|Jordan Retro 3|crema y gris|Jordan
5050|Adidas|negro y blanco|Adidas
4517|Jordan Retro 1|azul y blanco|Jordan
4919|Adidas|beige y blanco|Adidas
4903|Adidas Superstar Bob Esponja|rosado|Adidas
4904|Adidas Superstar|gris y negro|Adidas
4890|Adidas|negro y rojo|Adidas
4869|Adidas|negro y blanco|Adidas
4868|Adidas|blanco y negro|Adidas
4867|Adidas|negro y blanco|Adidas
4866|Adidas|negro y blanco|Adidas
4856|Adidas F50 guayo|blanco y dorado|Adidas
4852|Adidas F50 guayo|azul y rosado|Adidas
4788|Adidas Superstar|blanco y rojo|Adidas
4312|Adidas Spezial|café y crema|Adidas
4239|Adidas|gris|Adidas
3982|Adidas Superstar|blanco, azul y naranja|Adidas
3783|Adidas Superstar|azul oscuro|Adidas
5039|Armani Exchange|negro|Otras
132|Armani Exchange|negro|Otras
2486|Armani Exchange|negro y blanco|Otras
827|Converse Chuck Taylor plataforma|negro|Converse
5047|Nike|negro|Nike
5046|Nike|negro|Nike
5041|New Balance 9060|crema|New Balance
4915|New Balance 9060|gris y blanco|New Balance
4842|New Balance 9060|café, vino y verde|New Balance
4841|New Balance 9060|blanco|New Balance
4834|New Balance 9060|blanco y gris|New Balance
3937|New Balance 9060|blanco y crema|New Balance
1350|New Balance 9060|gris y blanco|New Balance
4874|On Cloud|negro y blanco|On Cloud
4891|On Cloud|negro y blanco|On Cloud
4858|On Cloud|gris azulado y blanco|On Cloud
4673|On Cloud|gris y blanco|On Cloud
4590|On Cloud|crema y rosado|On Cloud
3734|On Cloud|negro y blanco|On Cloud
1716|On Cloud|negro y blanco|On Cloud
1184|On Cloud|blanco y gris|On Cloud
5026|Puma|blanco y azul|Puma
4847|Puma|blanco, rojo y azul|Puma
4122|Puma Suede XL|negro y crema|Puma
1338|Puma Suede|negro y blanco|Puma
4872|Reebok|blanco|Reebok
4815|Under Armour bota|negro|Under Armour
5051|Vans Knu Skool|negro y blanco|Vans
4885|Vans Knu Skool|blanco y crema|Vans
5052|Vans Knu Skool|negro y blanco|Vans"""
INFO={l.split('|')[0]:l.split('|')[1:] for l in raw.split('\n')}
rows=json.load(open('/tmp/det/inf_new.json'))
def thumb(src,out,W=640,H=800):
    im=Image.open(src).convert('RGB');bg=im.copy();s=max(W/bg.width,H/bg.height);bg=bg.resize((int(bg.width*s)+1,int(bg.height*s)+1),Image.LANCZOS)
    bg=bg.crop(((bg.width-W)//2,(bg.height-H)//2,(bg.width-W)//2+W,(bg.height-H)//2+H)).filter(ImageFilter.GaussianBlur(W*0.037))
    s=min(W/im.width,H/im.height);fg=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);bg.paste(fg,((W-fg.width)//2,(H-fg.height)//2));bg.save(out,quality=90)
new=[];caps=[];miss=[]
for code,v in rows.items():
    img,tm,cap=v[0];ref=code[1:]
    if ref not in INFO:miss.append(ref);continue
    name,col,m=INFO[ref]
    g=re.search(r'REF\s*\d+\s*([DH])',cap)[1]
    L=int(re.search(r'PRECIO\s*\$?\s*(\d{2,3})\.000',cap.replace('*',''))[1])
    cm=re.search(r'(?:CAJA\s*&\s*)?DOCENA\s*\$?\s*(\d{2,3})\.000',cap.replace('*',''))
    cb=int(cm[1]) if cm else None
    z=None
    if re.search(r'\n\d{1,3}-\d{1,3}',cap):
        z=set()
        for a,b in re.findall(r'(?m)^(\d{1,3})-(\d{1,3})$',cap):
            a,b=int(a),int(b);z.add(a if a>=28 else b)
        z=sorted(z)
    if not z:z={'D':[36,37,38,39]}.get(g,[40,41,42,43,44])
    t=tstr(z);f='%s-%s.jpg'%(code,g)
    if f in byf:continue
    par=L+(20 if L<=65 else 15)
    src='/tmp/b1src/%s.jpg'%code;im=Image.open('/tmp/z9/inf/'+img).convert('RGB');im.thumbnail((1280,1600),Image.LANCZOS);im.save(src,quality=92)
    path='%s/%03d_%s'%(OUT,len(caps)+1,f);lab='%s/%s'%(f[:-4],t.lower())
    if pill(im) is None:cover_nn(src,lab,path)
    else:cover3(src,lab,path)
    sn,si=slot();e=dict(f=f,b='B1',n=name,r=[code],t=t,c=col,z=z,g=g,m=m,s=sn,i=si,u=u,d='9/12',x=1 if cb else 0)
    if not cb:e.pop('x')
    new.append(e);byf[f]=e;thumb(path,'p/'+f)
    cp='*%s* Ref _%s_\n*$%d.000*\n*%s*\n~%s~'%(name,code,par,t,col)
    if cb:cp+='\n📦 _$%d.000 por caja_'%(cb+5)
    caps.append(dict(f=f,fn=os.path.basename(path),cap=cp,lista=L,caja=(cb+5) if cb else None,par=par))
print('faltan',miss)
D+=new
TW,TH=420,525
for sn in sorted({e['s'] for e in new}):
    sh=Image.new('RGB',(4*TW,3*TH),'white')
    for d in D:
        if d['s']==sn:
            im=Image.open('p/'+d['f']).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);i=d['i'];sh.paste(im,((i%4)*TW+(TW-im.width)//2,(i//4)*TH+(TH-im.height)//2))
    sh.save('s/%03d.jpg'%sn,quality=66,optimize=True)
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(caps,open('/tmp/caps_b1_0912.json','w'),ensure_ascii=False)
print('nuevas',len(new),'sin caja',sum(1 for c in caps if not c['caja']))
