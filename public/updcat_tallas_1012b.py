import re,json,collections
exec(open('updcat_b3b4b5_2211.py').read().split("os.chdir")[0].split("def pub")[0])
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1])
def load(p):
    m={}
    for l in open(p):
        c,s=l.split();m[c]=[] if s=='-' else [int(x) for x in s.split(',')]
    return m
SRC={'B0':('/tmp/est/b0.txt',''),'B6':('/tmp/est/b6.txt','6'),'B8':('/tmp/est/b8.txt','8'),'B3':('/tmp/est/b3.txt','3'),'B9':('/tmp/est/b9.txt','9'),'B1':('/tmp/est/b1.txt','F')}
stat=collections.Counter()
for b,(p,pre) in SRC.items():
    M=load(p)
    for d in D:
        if d['b']!=b:continue
        codes=[]
        if b=='B1':
            codes=[d['f'].split('-')[0][1:]]
            r=[]
        for r in ([] if b=='B1' else d['r']):
            r=r.strip('_');codes.append(r[len(pre):] if pre and r.startswith(pre) else r)
        if not any(c in M for c in codes):stat[b,'sin_sistema']+=1;d['a']=1;continue
        s=sorted({x for c in codes for x in M.get(c,[])})
        g=d['g']
        if g=='D':s=[x for x in s if x<=41]
        elif g=='H':s=[x for x in s if x>=38]
        elif g=='N':s=[x for x in s if x<=35]
        if not s:stat[b,'agotado']+=1;d['a']=1;continue
        old=d['z'];d['z']=s;d['t']=tstr(s);d['rt']=1
        if len(s)<=3:d['a']=1;stat[b,'pocas']+=1
        else:d.pop('a',None);stat[b,'ok']+=1
        if s!=old:stat[b,'cambio']+=1
print(dict(stat))
open('index.html','w',encoding='utf-8').write(h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):])
