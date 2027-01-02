"""v41 (written by p28/apply28.py) -> v42: v42t.js eklenir, data/tvradyo30.js ve data/sorular-tv.js baglanir"""
import os
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(D+'/../..'); h=open(R+'/index.html',encoding='utf8').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:80]); h=h.replace(a,b)
m='/* ================= boot ================= */'; r(m,open(D+'/v42t.js',encoding='utf8').read()+'\n'+m)
r("APP_VER='v41'","APP_VER='v42'"); h=h.replace('?v=41b"','?v=42"')
t='<script src="data/sorular-oyun.js?v=42"></script>'; r(t,t+'<script src="data/tvradyo30.js?v=42"></script><script src="data/sorular-tv.js?v=42"></script>')
open(R+'/index.html','w',encoding='utf8').write(h); print(len(h))
