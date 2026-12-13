import re,json,os,sys,shutil
sys.path.insert(0,'/tmp')
from b9pad import cover3
from PIL import Image,ImageFilter
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
OUT='/home/claude/send_b0_1312';shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT)
Z='/tmp/bz/LA_CENTRAL_____a10859/'
smax=max(d['s'] for d in D);S=[smax,sum(1 for d in D if d['s']==smax)]
def slot():
    if S[1]>=12:S[0]+=1;S[1]=0
    r=(S[0],S[1]);S[1]+=1;return r
u=int(max(d.get('u',0) for d in D))+1
def tstr(z):
    out=[];run=[]
    for n in z:
        if run and n==run[-1]+1:run.append(n)
        else:
            if run:out.append(run)
            run=[n]
    if run:out.append(run)
    return ' / '.join(('%dEUR'%r[0]) if len(r)==1 else ('%dEUR al %dEUR'%(r[0],r[-1]) if len(r)>2 else '%dEUR-%dEUR'%(r[0],r[-1])) for r in out)
def thumb(src,out,W=640,H=800):
    im=Image.open(src).convert('RGB');bg=im.copy();s=max(W/bg.width,H/bg.height);bg=bg.resize((int(bg.width*s)+1,int(bg.height*s)+1),Image.LANCZOS)
    bg=bg.crop(((bg.width-W)//2,(bg.height-H)//2,(bg.width-W)//2+W,(bg.height-H)//2+H)).filter(ImageFilter.GaussianBlur(W*0.037))
    s=min(W/im.width,H/im.height);fg=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);bg.paste(fg,((W-fg.width)//2,(H-fg.height)//2));bg.save(out,quality=90)
# tallas reales Estock (solo donde coincide genero/catalogo)
real={'02867':[36,37,38,39],'02876':[36,37,38,39],'02879':[36,37,38,39],'02891':[36,37,38,39],'02835':[40,41,42,43,44],'02815':[40,41,42,43,44],'02817':[40,41,42,43,44],'01575':[36,37,38,39],'00858':[36,37,40,41,42,43,44],'02862':[40,41,42,43,44],'02833':[40,41,43],'02812':[40,42,44]}
upd=[]
for d in D:
    if d['b']=='B0' and len(d['r'])==1 and d['r'][0] in real:
        z=real[d['r'][0]];d['z']=z;d['t']=tstr(z);d['d']='13/12'
        if len(z)<=3:d['a']=1
        else:d.pop('a',None)
        d.pop('h',None);upd.append(d['r'][0])
new=[];caps=[]
for ref,img,fn,name,col,z,g,L,box in [('00036','IMG-20261213-WA0034.jpg','00036-DH.jpg','Nike Air Force 1','negro',[36,37,40,41,42,43,44,45],'DH',70,46),('02005','IMG-20261213-WA0315.jpg','02005-H.jpg','Nike running','gris y negro',[40],'H',50,None)]:
    t=tstr(z);sn,si=slot()
    e=dict(f=fn,b='B0',n=name,r=[ref],t=t,c=col,z=z,g=g,m='Nike',s=sn,i=si,u=u,d='13/12')
    if len(z)<=3:e['a']=1
    if box:e['x']=1
    new.append(e)
    path='%s/%02d_%s'%(OUT,len(caps)+1,fn);cover3(Z+img,'%s/%s'%(fn[:-4],t.lower()),path);thumb(path,'p/'+fn)
    cap='*%s* Ref _%s_\n*$%d.000*\n*%s*\n~%s~'%(name,ref,L+5,t,col)
    if box:cap+='\n📦 _$%d.000 por caja_'%(box+5)
    caps.append(dict(f=fn,fn=os.path.basename(path),cap=cap,lista=L,box=box))
D+=new
TW,TH=420,525
for sn in sorted({e['s'] for e in new}):
    sh=Image.new('RGB',(4*TW,3*TH),'white')
    for d in D:
        if d['s']==sn:
            im=Image.open('p/'+d['f']).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);i=d['i'];sh.paste(im,((i%4)*TW+(TW-im.width)//2,(i//4)*TH+(TH-im.height)//2))
    sh.save('s/%03d.jpg'%sn,quality=66,optimize=True)
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(caps,open('/tmp/caps_b0_1312.json','w'),ensure_ascii=False)
print('upd',upd);[print(c['fn'],c['cap'].replace('\n',' / ')) for c in caps]
