import json,re
h=open('/home/claude/w/p14/index.orig.html',encoding='utf8').read()
j=open('/home/claude/w/p14/learn26.js',encoding='utf8').read()
d=open('/home/claude/w/p14/data14.json',encoding='utf8').read()
j=j.replace('/*__DATA14__*/null',d)
m='/* ================= boot ================= */'; assert h.count(m)==1
h=h.replace(m,j+'\n'+m)
h=re.sub(r"APP_VER='v\d+'","APP_VER='v26'",h,count=1)
h=h.replace('?v=25"','?v=26"')
open('/home/claude/snt-spt-101/index.html','w',encoding='utf8').write(h)
print(len(h), h.count('?v=26'))
