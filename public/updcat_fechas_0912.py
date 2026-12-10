import re,json,sys,os
sys.path.insert(0,'/tmp/det')
from refs9 import *
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1])
catx={}
for d in D:
    for q in d['r']:catx.setdefault((d['b'],q.strip('_')),[]).append(d)
def tstr(z):
    out=[];run=[]
    for n in z:
        if run and n==run[-1]+1:run.append(n)
        else:
            if run:out.append(run)
            run=[n]
    if run:out.append(run)
    return ' / '.join(('%dEUR'%r[0]) if len(r)==1 else ('%dEUR al %dEUR'%(r[0],r[-1]) if len(r)>2 else '%dEUR-%dEUR'%(r[0],r[-1])) for r in out)
def sizes(b,cap):
    if b in('B4','B5'):
        m=re.search(r'(?:Euro|EURO)\s*\(?\s*([\d][\d ,\-yY alAL]*)',cap)
        if not m:return None
        s=m[1].strip()
        r=re.match(r'(\d\d)\s*(?:al|AL|a)\s*(\d\d)',s)
        if r:return list(range(int(r[1]),int(r[2])+1))
        zs=[int(x) for x in re.findall(r'\b(\d\d)\b',s)];return sorted(set(zs)) or None
    if b=='B1':
        z=[]
        for a,c in re.findall(r'(?m)^\s*(\d{1,2})-(\d{1,2})\s*$',cap):
            a,c=int(a),int(c);t=a if 28<=a<=46 else (c if 28<=c<=46 else None)
            if t:z.append(t)
        return sorted(set(z)) or None
    return None
stats={}
for k,(b,rx,pre) in cfg.items():
    n=0;done=set()
    for tm,img,cap in blocks(k):
        for r in re.finditer(rx,cap):
            ref=pre+r[1]
            for e in catx.get((b,ref),[]):
                z=sizes(b,cap)
                if z and len(e.get('g',''))<=2 and ('_' not in e['f']):e['z']=z;e['t']=tstr(z)
                e['d']='9/12';e.pop('a',None);e.pop('h',None);done.add(e['f'])
            break
    stats[k]=len(done)
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
print(stats)
