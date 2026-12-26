import json,subprocess,os
D=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.abspath(D+'/../..')
h=subprocess.run(['git','-C',REPO,'show','5195aa5:index.html'],capture_output=True,check=True).stdout.decode('utf8')
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:90]); h=h.replace(a,b)
d=json.load(open(D+'/data21.json',encoding='utf8')); LG=('tr','fr','en')
d['cc']={l.split('|')[0]:dict(zip(LG,l.rstrip('\n').split('|')[1:])) for l in open(D+'/countries21.txt',encoding='utf8')}
j=open(D+'/learn33.js',encoding='utf8').read().replace('/*__DATA21__*/null',json.dumps(d,ensure_ascii=False,separators=(',',':')))
h=h.replace('?v=32a"','?v=33"'); r("APP_VER='v32'","APP_VER='v33'")
r("const PMB=['photo','newmedia','print','architecture','arch'];","const PMB=['photo','newmedia','print','architecture','arch','performance','installation','concept'];")
m='/* ================= boot ================= */'; r(m,j+'\n'+m)
open(REPO+'/index.html','w',encoding='utf8').write(h); print(len(h))
