"""kaynak30.txt -> gorsel30.json : slug -> [[url,link,credit,lic,from], ...]. MoMA addresses come from MoMA's open collection data (Artworks.csv); Commons rows (C/S/W) are filled from commons30.json."""
import csv,json,os,sys
D=os.path.dirname(os.path.abspath(__file__)); A={}
ids={p for l in open(D+'/kaynak30.txt',encoding='utf8') if '|M|' in l for p in l.strip().split('|')[2].split()}
M={r['ObjectID']:r for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')) if r['ObjectID'] in ids}
CM=json.load(open(D+'/commons30.json',encoding='utf8')) if os.path.exists(D+'/commons30.json') else {}
for l in open(D+'/kaynak30.txt',encoding='utf8'):
    if l[0]=='#' or not l.strip(): continue
    s,k,*v=l.rstrip('\n').split('|'); o=A.setdefault(s,[])
    if k=='T': o+=[[f'https://image.tmdb.org/t/p/w780/{p}.jpg','https://www.themoviedb.org/'+v[0],'','© rights holders · TMDB','TMDB'] for p in v[1].split()]
    if k=='M': o+=[[M[i]['ImageURL'],f'https://www.moma.org/collection/works/{i}','','© rights holders · MoMA','MoMA'] for i in v[0].split()]
    if k=='E': o+=[['https://www.eai.org/user_files/images/title/'+f,'https://www.eai.org/titles/'+v[0],'','© rights holders · EAI','EAI'] for f in v[1].split()]
    if k=='U': o+=[[u,v[1],'','© rights holders · '+v[2],v[2]] for u in v[0].split()]
    if k in "CSW": o+=CM.get(s,[])
json.dump(A,open(D+'/gorsel30.json','w',encoding='utf8'),ensure_ascii=False,indent=0); print(len(A),sum(map(len,A.values())),[s for s in A if not A[s]])
