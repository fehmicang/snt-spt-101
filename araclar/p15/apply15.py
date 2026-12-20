import re
h=open('/home/claude/w/p15/orig/index.html',encoding='utf8').read()
j=open('/home/claude/w/p15/learn27.js',encoding='utf8').read()
d=open('/home/claude/w/p15/data15.json',encoding='utf8').read()
j=j.replace('/*__DATA15__*/null',d)+'\n'+open('/home/claude/w/p15/learn27b.js',encoding='utf8').read()+'\n'+open('/home/claude/w/p15/learn27c.js',encoding='utf8').read()+'\n'+open('/home/claude/w/p15/learn27d.js',encoding='utf8').read()
m='/* ================= boot ================= */'; assert h.count(m)==1
h=h.replace(m,j+'\n'+m)
h=re.sub(r"APP_VER='v\d+'","APP_VER='v27.3'",h,count=1)
n=h.count('?v=26"'); h=h.replace('?v=26"','?v=273"')
open('/home/claude/snt-spt-101/index.html','w',encoding='utf8').write(h)
print(len(h),n)
