import re,json,os,sys,shutil
from PIL import Image
exec(open('updcat_b3b4b5_2211.py').read().split("os.chdir")[0].split("def pub")[0])
os.chdir('/home/claude/cat-logo-local4b/public')
sys.path.insert(0,'/tmp/jd');sys.path.insert(0,'/tmp/nb')
import importlib.util
def load(p):
    s=importlib.util.spec_from_file_location('m'+str(abs(hash(p))),p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
J=load('/tmp/jd/est.py');N=load('/tmp/nb/est.py');OU=load('/tmp/b1w/est.py')
DRY='--dry' in sys.argv
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1])
u=int(max(d.get('u',0) for d in D))+1
# code -> (g,z,box) per brand group
G={'Jordan':{},'New Balance':{},'OU':{}}
for c,(nm,g,cu,z,bx) in J.E.items():G['Jordan'][c]=(g,z,bx)
for c,(g,cu,z,bx) in N.E.items():G['New Balance'][c]=(g,z,bx)
for c,(m,g,cu,z,bx) in OU.E.items():G['OU'][str(c)]=(g,z,bx)
BOXONLY={'Jordan':set(J.BOXONLY),'New Balance':set(),'OU':{'4858','4926'}}
MB={'Jordan':'Jordan','New Balance':'New Balance','On Cloud':'OU','On':'OU','On Running':'OU','Under Armour':'OU'}
BCAST=set()
for c in J.E:
    nm,g,cu,z,bx=J.E[c]
    if J.comp(g,z) and c not in('4977','5100'):BCAST.add('Jordan:'+c)
for c in '876 1350 4276 4282 4706 1039 4716 4792 4834 4928 4930 4931 4933 4934 4935 4948 4936 4937 4938 4939 4942 818 1741 1097'.split():BCAST.add('New Balance:'+c)
for c in '1733 4030 1778 4162 4815 5076 5077 349 3177 3524 3727 4821 4924'.split():BCAST.add('OU:'+c)
pat=re.compile(r'^(\d+)-([DHN])\.jpg$')
st=dict(upd=0,agot=0,boxonly=0,miss=[],bc=0)
seen=set()
for d in D:
    if d['b']!='B1':continue
    m=pat.match(d['f'])
    if not m or m[1][0]!='1':continue
    code=m[1][1:];g=m[2]
    k=next((kk for kk in G if code in G[kk] and G[kk][code][0]==g),None) or next((kk for kk in G if code in G[kk]),None) or MB.get(d['m'])
    if k is None:continue
    ent=G[k].get(code)
    if ent and ent[0]==g:
        _,z,bx=ent;seen.add((k,code))
        d['z']=list(z);d['t']=tstr(z);d['rt']=1;d['d']='17/12';d.pop('h',None)
        if len(z)<=3:d['a']=1
        else:d.pop('a',None)
        if bx:d['x']=1
        else:d.pop('x',None)
        if k+':'+code in BCAST:d['u']=u;st['bc']+=1
        st['upd']+=1
    elif code in BOXONLY[k]:
        d['x']=1;st['boxonly']+=1;seen.add((k,code))
    else:
        if not d.get('a'):d['a']=1;st['agot']+=1
for k in G:
    for c in G[k]:
        if (k,c) not in seen:st['miss'].append(k+':'+c)
# new UA entries
NEW=[('11733','Under Armour bota','negro',[40,41,42,43],1),('14030','Under Armour bota','negro',[40,41,42,43,44],1),('15076','Under Armour bota','beige',[40,41,42,43,44],1),('15077','Under Armour bota','beige',[40,41,42,43,44],1)]
smax=max(d['s'] for d in D)+1;added=[]
for idx,(code,n,col,z,x) in enumerate(NEW):
    f=code+'-H.jpg'
    if any(d['f']==f for d in D):continue
    e=dict(f=f,b='B1',n=n,r=[code+'_'],t=tstr(z),c=col,z=z,g='H',m='Under Armour',s=smax,i=idx,u=u,d='17/12',x=1,rt=1)
    D.append(e);added.append(f)
    if not DRY:
        src=[p for p in os.popen("ls /home/claude/send_b1_1712/*_%s.jpg"%f[:-4]).read().split()][0]
        im=Image.open(src).convert('RGB').resize((640,800),Image.LANCZOS);im.save('p/'+f,quality=90)
if added and not DRY:
    TW,TH=420,525;sh=Image.new('RGB',(4*TW,3*TH),'white')
    for idx,f in enumerate(added):
        im=Image.open('p/'+f).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);sh.paste(im,((idx%4)*TW+(TW-im.width)//2,(idx//4)*TH+(TH-im.height)//2))
    sh.save('s/%d.jpg'%smax,quality=66,optimize=True)
print({k:v for k,v in st.items() if k!='miss'},'added',added,'sin entrada en catalogo (no tocadas):',len(st['miss']),st['miss'])
if not DRY:
    h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
