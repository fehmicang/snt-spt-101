import subprocess,os
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(D+'/../..')
h=subprocess.run(['git','-C',R,'show','77c265f:index.html'],capture_output=True,check=True).stdout.decode('utf8')
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:80]); h=h.replace(a,b)
m='/* ================= boot ================= */'
r(m,open(D+'/v37.js',encoding='utf8').read()+'\n'+m)
r("s.review=(s.review||[]).concat(warm,check);","s.review=(s.review||[]).concat(order37(warm,check));")
r("const ws=CAT.works.filter(x=>x.id!==w.id&&x.c&&DET_MED.includes(x.m)&&wFits(x,sc));","const ws=CAT.works.filter(x=>x.id!==w.id&&x.c&&DET_MED.includes(x.m)&&wFits(x,sc)&&(k!=='which'||!x.hv));")
r("APP_VER='v36'","APP_VER='v37'"); h=h.replace('?v=36"','?v=37"')
r('<script src="data/katalog.js?v=37"></script>','<script src="data/katalog.js?v=37"></script><script src="data/havuz.js?v=37"></script><script src="data/sokak.js?v=37"></script><script src="data/acilar.js?v=37"></script>')
open(R+'/index.html','w',encoding='utf8').write(h); print(len(h))
