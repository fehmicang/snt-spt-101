"""v35 UX layer on top of v34: inserts ux35.js before boot."""
import subprocess,os
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(D+'/../..')
h=subprocess.run(['git','-C',R,'show','e6a9594:index.html'],capture_output=True,check=True).stdout.decode('utf8')
m='/* ================= boot ================= */'; assert h.count(m)==1
h=h.replace(m,open(D+'/ux35.js',encoding='utf8').read()+'\n'+m); assert h.count("APP_VER='v34'")==1
h=h.replace("APP_VER='v34'","APP_VER='v35'").replace('?v=34"','?v=35b"'); open(R+'/index.html','w',encoding='utf8').write(h); print(len(h))
