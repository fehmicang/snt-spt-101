"""v39 (9e239dc) -> v40: v40.js eklenir, data/sozluk.js baglanir. Once veri.py calistirilir."""
import subprocess,os
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(D+'/../..')
h=subprocess.run(['git','-C',R,'show','9e239dc:index.html'],capture_output=True,check=True).stdout.decode('utf8')
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:80]); h=h.replace(a,b)
m='/* ================= boot ================= */'
r(m,open(D+'/v40.js',encoding='utf8').read()+'\n'+m)
r("APP_VER='v39'","APP_VER='v40'"); h=h.replace('?v=39"','?v=40b"')
t='<script src="data/kareler.js?v=40b"></script>'
r(t,t+'<script src="data/sozluk.js?v=40b"></script>')
open(R+'/index.html','w',encoding='utf8').write(h); print(len(h))
