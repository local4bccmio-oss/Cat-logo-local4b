import re,json,os,sys,shutil
sys.path.insert(0,'/tmp')
from b9pad import cover3,cover_nn
from b9cover import pill
from PIL import Image,ImageFilter
exec(open('updcat_b3b4b5_2211.py').read().split("os.chdir")[0].split("def pub")[0])
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1])
rows=json.load(open('/tmp/fiera10.json'))
OUT='/home/claude/send_b1_1012';shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT);os.makedirs('/tmp/b1src10',exist_ok=True)
def thumb(src,out,W=640,H=800):
    im=Image.open(src).convert('RGB');bg=im.copy();s=max(W/bg.width,H/bg.height);bg=bg.resize((int(bg.width*s)+1,int(bg.height*s)+1),Image.LANCZOS)
    bg=bg.crop(((bg.width-W)//2,(bg.height-H)//2,(bg.width-W)//2+W,(bg.height-H)//2+H)).filter(ImageFilter.GaussianBlur(W*0.037))
    s=min(W/im.width,H/im.height);fg=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);bg.paste(fg,((W-fg.width)//2,(H-fg.height)//2));bg.save(out,quality=90)
u=int(max(d.get('u',0) for d in D))+1
caps=[];info=[];touched=set()
for r in rows:
    code='1'+r['ref'];d=[x for x in D if x['b']=='B1' and x['f'].startswith(code+'-')][0];f=d['f']
    L=r['L'];cb=r['cb']
    if cb is not None and cb>L:info.append((code,'caja>lista, sin caja'));cb=None
    src='/tmp/b1src10/%s.jpg'%code;im=Image.open('/home/claude/fiera10/'+r['img']).convert('RGB');im.thumbnail((1280,1600),Image.LANCZOS);im.save(src,quality=92)
    z=d['z'];t=tstr(z);lab='%s/%s'%(f[:-4],t.lower())
    path='%s/%03d_%s'%(OUT,len(caps)+1,f)
    mode='pill' if pill(im) else 'nopill'
    (cover3 if mode=='pill' else cover_nn)(src,lab,path)
    thumb(path,'p/'+f)
    d['d']='10/12';d['u']=u;d['t']=t
    if cb:d['x']=1
    else:d.pop('x',None)
    if code not in d['r']:d['r']=[code]+d['r']
    touched.add(d['s'])
    par=L+(20 if L<=65 else 15)
    cp='*%s* Ref _%s_\n*$%d.000*\n*%s*\n~%s~'%(d['n'],code,par,t,d['c'])
    if cb:cp+='\n📦 _$%d.000 por caja_'%(cb+5)
    caps.append(dict(f=f,fn=os.path.basename(path),cap=cp,lista=L,caja=(cb+5) if cb else None,par=par,a=d.get('a',0),mode=mode,ref=r['ref'],g=r['g'],cb=cb))
TW,TH=420,525
for sn in sorted(touched):
    sh=Image.new('RGB',(4*TW,3*TH),'white')
    for d in D:
        if d['s']==sn:
            im=Image.open('p/'+d['f']).convert('RGB');im.thumbnail((TW,TH),Image.LANCZOS);i=d['i'];sh.paste(im,((i%4)*TW+(TW-im.width)//2,(i//4)*TH+(TH-im.height)//2))
    sh.save('s/%03d.jpg'%sn,quality=66,optimize=True)
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
json.dump(caps,open('/tmp/caps_b1_1012.json','w'),ensure_ascii=False)
print(len(caps),'sprites',len(touched),info,[ (c['ref'],c['mode']) for c in caps if c['mode']=='nopill'])
