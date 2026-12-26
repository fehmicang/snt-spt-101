import re,subprocess,os
D=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.abspath(D+'/../..')
h=subprocess.run(['git','-C',REPO,'show','881d59c:index.html'],capture_output=True,check=True).stdout.decode('utf8')
j=open(D+'/learn30.js',encoding='utf8').read().replace('/*__DATA18__*/null',open(D+'/data18.json',encoding='utf8').read())
m='/* ================= boot ================= */'; assert h.count(m)==1
h=h.replace(m,j+'\n'+m); h,n0=re.subn(r"APP_VER='v[\d.]+'","APP_VER='v30'",h,count=1); n=h.count('?v=29"'); h=h.replace('?v=29"','?v=30"')
a='const DICT={fr:{},en:{}}; const PH={fr:{list:[],first:{}},en:{list:[],first:{}}};'; assert h.count(a)==1
# dictionaries without Object.prototype: the word "constructor" in a text used to break the English view
h=h.replace(a,'const nodict=()=>Object.create(null); const DICT={fr:nodict(),en:nodict()}; const PH={fr:{list:[],first:nodict()},en:{list:[],first:nodict()}};')
open(REPO+'/index.html','w',encoding='utf8').write(h); print(len(h),n0,n)
