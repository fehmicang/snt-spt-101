import re
h=open('/home/claude/w/p16/orig/index.html',encoding='utf8').read()
j=open('/home/claude/w/p16/learn28.js',encoding='utf8').read()
d=open('/home/claude/w/p16/data16.json',encoding='utf8').read()
j=j.replace('/*__DATA16__*/null',d)
m='/* ================= boot ================= */'; assert h.count(m)==1
h=h.replace(m,j+'\n'+m)
h,n0=re.subn(r"APP_VER='v[\d.]+'","APP_VER='v28'",h,count=1)
n=h.count('?v=273"'); h=h.replace('?v=273"','?v=28"')
open('/home/claude/snt-spt-101/index.html','w',encoding='utf8').write(h)
print(len(h),n0,n)
