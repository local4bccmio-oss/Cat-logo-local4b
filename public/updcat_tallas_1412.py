import re,json,collections,sys
DRY=len(sys.argv)>1
def tstr(z):
    out=[];run=[]
    for n in z:
        if run and n==run[-1]+1:run.append(n)
        else:
            if run:out.append(run)
            run=[n]
    if run:out.append(run)
    return ' / '.join(('%dEUR'%r[0]) if len(r)==1 else ('%dEUR-%dEUR'%(r[0],r[1]) if len(r)==2 else '%dEUR al %dEUR'%(r[0],r[-1])) for r in out)
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1])
def load(b):
    m={}
    for e in open('/tmp/est1412/%s.txt'%b).read().replace('\n','').split(';'):
        if not e.strip():continue
        c,s,*_=e.split(':')
        m[c]=sorted({int(s[i:i+2]) for i in range(0,len(s),2)})
    return m
PRE={'B0':'','B1':'1','B3':'3','B6':'6','B8':'','B9':'9'}
stat=collections.Counter();seen=collections.defaultdict(set);chg=[]
for b,pre in PRE.items():
    M=load(b)
    for d in D:
        if d['b']!=b:continue
        cands=[]
        for r in d['r']:
            r=r.strip('_')
            cands.append(r)
            if pre and r.startswith(pre):cands.append(r[len(pre):])
        if b=='B1':cands.append(d['f'].split('-')[0][1:])
        hit=[c for c in dict.fromkeys(cands) if c in M]
        if not hit:
            stat[b,'sin_sistema']+=1
            if not d.get('a'):d['a']=1;stat[b,'a_nuevo']+=1
            continue
        for c in hit:seen[b].add(c)
        s=sorted({x for c in hit for x in M[c]})
        g=d['g']
        if g=='D':s=[x for x in s if x<=41]
        elif g=='H':s=[x for x in s if x>=38]
        elif g=='N':s=[x for x in s if x<=35]
        if not s:
            stat[b,'agotado']+=1;d['a']=1;continue
        old=list(d['z']);d['z']=s;d['t']=tstr(s);d['rt']=1
        if len(s)<=3:d['a']=1;stat[b,'pocas']+=1
        else:d.pop('a',None);stat[b,'ok']+=1
        if d.get('h'):d.pop('h');stat[b,'visible_de_nuevo']+=1
        if s!=old:stat[b,'cambio']+=1
    notin=[c for c in M if c not in seen[b] and len(M[c])>=4]
    print(b,'en sistema',len(M),'sin tarjeta (>=4 tallas):',len(notin),notin[:60])
for k,v in sorted(stat.items()):print(k,v)
if not DRY:open('index.html','w',encoding='utf-8').write(h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):])
