"""acilar.txt -> data/acilar.js ; acilar_red.txt : elenen eser ya da dosya numaralari"""
import json,os,collections
D=os.path.dirname(os.path.abspath(__file__)); R=D+'/../..'
V={}
for r in (open(D+'/acilar.txt').read().strip()+';'+open(D+'/acilar2.txt').read()+(';'+open(D+'/acilar3.txt').read() if os.path.exists(D+'/acilar3.txt') else '')).replace('\n',';').split(';'):
    p=r.strip().split(' ')
    if len(p)==2: V[p[0]]=[int(x) for x in p[1].split(',') if x]
EK=({k:v for k,v in json.load(open(D+'/aci_ek.json')).items() if v})
red=set(open(D+'/acilar_red.txt').read().split()) if os.path.exists(D+'/acilar_red.txt') else set()
# "ad#13" = o eserin 1. ve 3. ek acisi elendi; numaralar ILK eleme oncesi listeye goredir (id ile elenenler once cikar)
ids={x for x in red if x.isdigit()}; V={k:[i for i in v if str(i) not in ids] for k,v in V.items()}
for x in [x for x in red if '#' in x]:
    k,n=x.split('#')
    if k not in V: continue
    V[k]=[i for j,i in enumerate(V[k],1) if str(j) not in n]
c=collections.Counter(i for v in V.values() for i in v)
V={k:[i for i in v if c[i]==1 and str(i) not in red] for k,v in V.items() if k not in red}; V={k:v for k,v in V.items() if v}
V.update(EK)
open(R+'/data/acilar.js','w').write('window.ACILAR='+json.dumps(V,separators=(',',':'))+';\n'); print(len(V),sum(map(len,V.values())),[k for k,n in c.items() if n>1])
