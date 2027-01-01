"""v40 (34bf129) -> v41: v41.js eklenir, data/sinema28.js baglanir"""
import subprocess,os
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(D+'/../..')
h=subprocess.run(['git','-C',R,'show','34bf129:index.html'],capture_output=True,check=True).stdout.decode('utf8')
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:80]); h=h.replace(a,b)
m='/* ================= boot ================= */'; r(m,open(D+'/v41.js',encoding='utf8').read()+'\n'+open(D+'/../p29/v41g.js',encoding='utf8').read()+'\n'+m)
r("APP_VER='v40'","APP_VER='v41'"); h=h.replace('?v=40b"','?v=41"')
t='<script src="data/kareler.js?v=41"></script>'; r(t,t+'<script src="data/sinema28.js?v=41"></script><script src="data/oyunlar29.js?v=41"></script><script src="data/sorular-oyun.js?v=41"></script>')
h=h.replace('?v=41"','?v=41b"')
open(R+'/index.html','w',encoding='utf8').write(h); print(len(h))
