import re,json
h=open('index.html',encoding='utf-8').read();mm=re.search(r'const D=(\[.*?\]);\n',h,re.S);D=json.loads(mm[1]);byf={d['f']:d for d in D}
n=json.load(open('/tmp/det/inf_new.json'));caps={c['f']:c for c in json.load(open('/tmp/caps_b1_0912.json'))}
ch=0;sz=0
for code,v in n.items():
    cap=v[0][2];g=re.search(r'REF\s*\d+\s*([DH])',cap)[1];f='%s-%s.jpg'%(code,g);d=byf[f]
    if f in caps:
        d['r']=[code,code[1:]+'_'];continue
    d['d']='9/12';d.pop('a',None);d.pop('h',None);ch+=1
    if re.search(r'(?m)^\d{1,3}-\d{1,3}$',cap):
        z=set()
        for a,b in re.findall(r'(?m)^(\d{1,3})-(\d{1,3})$',cap):
            a,b=int(a),int(b);z.add(a if a>=28 else b)
        z=sorted(z)
        if z!=d['z']:d['z']=z;d['t']='%dEUR al %dEUR'%(z[0],z[-1]) if z==list(range(z[0],z[-1]+1)) else '-'.join(str(x) for x in z)+'EUR';sz+=1
    if len(d['z'])<=3:d['a']=1
print('repostes',ch,'tallas cambiadas',sz)
open('index.html','w',encoding='utf-8').write(h[:mm.start(1)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[mm.end(1):])
