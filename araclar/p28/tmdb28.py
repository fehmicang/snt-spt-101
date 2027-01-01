"""Film kareleri: TMDB_TOKEN=... python3 tmdb28.py bul | sayfa
bul: her film icin TMDB kaydi (ad + yil, yonetmenle dogrulanir) ve yazisiz kareler -> /tmp/tmdb28.json
sayfa: aday kareleri numarali temas sayfalarina dizer -> /tmp/t28-N.jpg (gozle secim). Anahtar yalniz ortam degiskeninden okunur."""
import json,os,sys,re,unicodedata,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor as TP
D=os.path.dirname(os.path.abspath(__file__)); A='https://api.themoviedb.org/3/'
nz=lambda s:re.sub('[^a-z]','',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower())
def get(p,**k):
    r=urllib.request.Request(A+p+'?'+urllib.parse.urlencode(k),headers={'Authorization':'Bearer '+os.environ['TMDB_TOKEN']}); return json.load(urllib.request.urlopen(r,timeout=30))
def films():
    for f in ('f1.txt','f2.txt'):
        for l in open(f'{D}/{f}',encoding='utf8'):
            if l.strip() and l[0]!='@': p=l.split('|'); yield p[0],p[1],p[3],int(p[4]),p[5]
def one(x):
    sl,en,fr,y,di=x; seen=set(); ds={nz(z.split()[-1]) for z in di.split(' & ')}
    for q in dict.fromkeys([re.sub(r'\s*\(.*?\)','',en),*re.findall(r'\((.*?)\)',en),fr]):
        for r in get('search/movie',query=q,include_adult='true')['results'][:8]:
            if r['id'] in seen or abs(int((r.get('release_date') or '0')[:4] or 0)-y)>4: continue
            seen.add(r['id']); m=get(f"movie/{r['id']}",append_to_response='credits,images',include_image_language='null')
            if ds&{nz(c['name'].split()[-1]) for c in m['credits']['crew'] if c['job']=='Director'}:
                b=[i for i in m['images']['backdrops'] if i['width']>=1000 and not i['iso_639_1']]
                return sl,{'id':m['id'],'t':m['title'],'d':m.get('release_date'),'crew':{j:[c['name'] for c in m['credits']['crew'] if c['job']==j] for j in ('Director','Director of Photography','Editor','Original Music Composer','Production Design')},'b':[i['file_path'][1:-4] for i in b][:9]}
    return sl,None
if sys.argv[1]=='bul':
    R=dict(TP(8).map(one,list(films()))); json.dump(R,open('/tmp/tmdb28.json','w'),ensure_ascii=False); print('bulunan',sum(bool(v) for v in R.values()),'yok',[k for k,v in R.items() if not v]); print('3ten az',{k:len(v['b']) for k,v in R.items() if v and len(v['b'])<3})
else:
    from PIL import Image,ImageDraw; import io
    R=json.load(open('/tmp/tmdb28.json')); rows=[(k,v) for k,v in R.items() if v and v['b']]
    img=lambda p:Image.open(io.BytesIO(urllib.request.urlopen(f'https://image.tmdb.org/t/p/w300/{p}.jpg',timeout=30).read())).convert('RGB').resize((210,118))
    for n in range(0,len(rows),9):
        S=Image.new('RGB',(1900,9*134),'white'); d=ImageDraw.Draw(S)
        for i,(k,v) in enumerate(rows[n:n+9]):
            d.text((4,i*134),k,fill='black')
            for j,im in enumerate(TP(9).map(img,v['b'])): S.paste(im,(j*211,i*134+14)); d.text((j*211+4,i*134+16),str(j+1),fill='yellow')
        S.save(f'/tmp/t28-{n//9}.jpg',quality=82)
