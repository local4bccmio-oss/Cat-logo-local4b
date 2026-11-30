import re,json,os,datetime as dt
os.chdir('/home/claude/cat-logo-local4b/public')
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
res=json.load(open('/tmp/w/b6_30_match.json'))
def dkey(s):return (int(s[3:5]),int(s[:2]))
nrep=0;skip=[]
for f,(k,s,_) in res.items():
    if s<0.8 or k not in byf:skip.append((f,k,round(s,2)));continue
    e=byf[k]
    if not e.get('d') or dkey('29/11')>dkey(e['d']):e['d']='29/11'
    e.pop('a',None);nrep+=1
AG=dt.date(2026,11,26);na=0;before=sum(1 for d in D if d['b']=='B6' and d.get('a'))
for d in D:
    if d['b']!='B6' or not d.get('d'):continue
    q=dt.date(2026,int(d['d'][3:5]),int(d['d'][:2]))
    if q<=AG or len(d['z'])<=3:d['a']=1;na+=1
after=sum(1 for d in D if d['b']=='B6' and d.get('a'))
h=h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):];open('index.html','w',encoding='utf-8').write(h)
print('reposts',nrep,'omitidos',skip,'agotado antes',before,'despues',after,'de',sum(1 for d in D if d['b']=='B6'))
