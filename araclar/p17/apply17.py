import re,subprocess,os
D=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.abspath(D+'/../..')
h=subprocess.run(['git','-C',REPO,'show','8416823:index.html'],capture_output=True,check=True).stdout.decode('utf8')
j=open(D+'/learn29.js',encoding='utf8').read().replace('/*__DATA17__*/null',open(D+'/data17.json',encoding='utf8').read())
m='/* ================= boot ================= */'; assert h.count(m)==1
h=h.replace(m,j+'\n'+m); h,n0=re.subn(r"APP_VER='v[\d.]+'","APP_VER='v29'",h,count=1); n=h.count('?v=28"'); h=h.replace('?v=28"','?v=29"')
open(REPO+'/index.html','w',encoding='utf8').write(h); print(len(h),n0,n)
