import json,subprocess,os
D=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.abspath(D+'/../..')
h=subprocess.run(['git','-C',REPO,'show','f10b29b:index.html'],capture_output=True,check=True).stdout.decode('utf8')
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:90]); h=h.replace(a,b)
d=json.load(open(D+'/data22.json',encoding='utf8')); LG=('tr','fr','en')
d['cc']={l.split('|')[0]:dict(zip(LG,l.rstrip('\n').split('|')[1:])) for l in open(D+'/countries22.txt',encoding='utf8')}
j=open(D+'/learn34.js',encoding='utf8').read().replace('/*__DATA22__*/null',json.dumps(d,ensure_ascii=False,separators=(',',':')))
h=h.replace('?v=33"','?v=34"'); r("APP_VER='v33'","APP_VER='v34'")
r("'performance','installation','concept'];","'performance','installation','concept','animation'];")
r("if(!['pf-asia','pf-mask','in-mem'].includes(c.g)) return false;","if(!['pf-asia','pf-mask','in-mem','pf-soc','in-env','anasia','ansouth'].includes(c.g)) return false;")
m='/* ================= boot ================= */'; r(m,j+'\n'+m)
open(REPO+'/index.html','w',encoding='utf8').write(h); print(len(h))
