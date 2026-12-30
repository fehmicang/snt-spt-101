import json,os
D=os.path.dirname(os.path.abspath(__file__));L=[]
for f in('m1.txt','m2.txt'):
  for l in open(D+'/'+f,encoding='utf8'):
    p=l.rstrip('\n').split('|')
    if l[0]=='@':L.append([p[0],p[6]])
    elif l[0]!='#' and l.strip():L.append([p[0],p[1]])
json.dump(L,open(D+'/aday.json','w',encoding='utf8'),ensure_ascii=False);print(len(L))
