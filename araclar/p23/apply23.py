import json,subprocess,os
D=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.abspath(D+'/../..')
h=subprocess.run(['git','-C',REPO,'show','fff109a:index.html'],capture_output=True,check=True).stdout.decode('utf8')
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:90]); h=h.replace(a,b)
d=json.load(open(D+'/data23.json',encoding='utf8'))
j=open(D+'/learn23.js',encoding='utf8').read().replace('/*__DATA23__*/null',json.dumps(d,ensure_ascii=False,separators=(',',':')))
assert h.count('?v=35c"')>5; h=h.replace('?v=35c"','?v=36"'); r("APP_VER='v35'","APP_VER='v36'")
r("const isPM=c=>isTrad(c)&&PMB.includes(c.br);","const MV23=new Set(); const isPM=c=>isTrad(c)&&(PMB.includes(c.br)||MV23.has(c.id));")
r("const gs=g=>CAT.people.filter(z=>!co.has(z.id)&&(z.g||[]).includes(g));","const gs=g=>CAT.people.filter(z=>!co.has(z.id)&&(z.g||[]).includes(g)&&(!MV23.has(c.id)||(z.m||[]).includes(w.m)));")
m='/* ================= v35:'; assert h.count(m)==1; h=h.replace(m,j+'\n'+m)
open(REPO+'/index.html','w',encoding='utf8').write(h); print(len(h))
