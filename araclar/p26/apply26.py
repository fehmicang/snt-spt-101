"""v38 (78aeeaa) -> v39: v39.js eklenir, data/guclendirme.js ve data/kareler.js baglanir"""
import subprocess,os
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(D+'/../..')
h=subprocess.run(['git','-C',R,'show','78aeeaa:index.html'],capture_output=True,check=True).stdout.decode('utf8')
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:80]); h=h.replace(a,b)
m='/* ================= boot ================= */'
r(m,open(D+'/v39.js',encoding='utf8').read()+'\n'+m)
r("APP_VER='v38'","APP_VER='v39'"); h=h.replace('?v=38b"','?v=39"')
t='<script src="data/muzeler.js?v=39"></script>'
r(t,t+'<script src="data/guclendirme.js?v=39"></script><script src="data/kareler.js?v=39"></script>')
open(R+'/index.html','w',encoding='utf8').write(h); print(len(h))
