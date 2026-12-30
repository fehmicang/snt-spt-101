import subprocess,os
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(D+'/../..')
h=subprocess.run(['git','-C',R,'show','693ff43:index.html'],capture_output=True,check=True).stdout.decode('utf8')
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:80]); h=h.replace(a,b)
m='/* ================= boot ================= */'
r(m,open(D+'/v38.js',encoding='utf8').read()+'\n'+m)
r("APP_VER='v37'","APP_VER='v38'"); h=h.replace('?v=37"','?v=38b"')
r('<script src="data/acilar.js?v=38b"></script>','<script src="data/acilar.js?v=38b"></script><script src="data/muzeler.js?v=38b"></script>')
open(R+'/index.html','w',encoding='utf8').write(h); print(len(h))
