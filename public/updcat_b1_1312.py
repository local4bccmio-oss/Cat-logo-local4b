import re,json,os,sys,shutil
sys.path.insert(0,'/tmp')
from b9pad import cover3,cover_nn
from b9cover import pill
from PIL import Image,ImageFilter
exec(open('updcat_b3b4b5_2211.py').read().split("os.chdir")[0].split("def pub")[0])
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
u=int(max(d.get('u',0) for d in D))+1
rep={'4932':(50,45),'4930':(60,55),'4939':(50,45),'4941':(60,55),'4942':(50,45),'4934':(50,45)}
for r,(L,cb) in rep.items():
    d=byf['1%s-D.jpg'%r];d['d']='13/12';d['u']=u;d.pop('a',None);d['x']=1
print('reposts',len(rep))
code='14796';f=code+'-D.jpg';assert f not in byf
z=[36,37,38,39];t=tstr(z)
e=dict(f=f,b='B1',n='Nike Dunk Low',r=[code],t=t,c='rosa',z=z,g='D',m='Nike',s=304,i=0,u=u,d='13/12',x=1)
assert not any(d['s']==304 for d in D)
OUT='/home/claude/send_b1_1312';shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT)
src='/tmp/g1/IMG-20261213-WA0162.jpg';im=Image.open(src).convert('RGB');im.thumbnail((1280,1600),Image.LANCZOS);im.save('/tmp/b1_14796.jpg',quality=92)
lab='%s/%s'%(f[:-4],t.lower());path=OUT+'/01_'+f;mode='pill' if pill(im) else 'nopill'
(cover3 if mode=='pill' else cover_nn)('/tmp/b1_14796.jpg',lab,path)
W,H=640,800;im=Image.open(path).convert('RGB');bg=im.copy();s=max(W/bg.width,H/bg.height);bg=bg.resize((int(bg.width*s)+1,int(bg.height*s)+1),Image.LANCZOS)
bg=bg.crop(((bg.width-W)//2,(bg.height-H)//2,(bg.width-W)//2+W,(bg.height-H)//2+H)).filter(ImageFilter.GaussianBlur(W*0.037))
s=min(W/im.width,H/im.height);fg=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);bg.paste(fg,((W-fg.width)//2,(H-fg.height)//2));bg.save('p/'+f,quality=90)
D.append(e)
TW,TH=420,525;sh=Image.new('RGB',(4*TW,3*TH),'white');im=Image.open('p/'+f).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);sh.paste(im,((TW-im.width)//2,(TH-im.height)//2));sh.save('s/304.jpg',quality=66,optimize=True)
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
L,cb=65,60;par=L+15;cap='*Nike Dunk Low* Ref _14796_\n*$%d.000*\n*%s*\n~rosa~\n📦 _$%d.000 por caja_'%(par,t,cb+5)
open('/home/claude/send_b1_1312/cap.txt','w').write(cap);print(mode,cap)
