import csv,json,re,collections,unicodedata,sys
csv.field_size_limit(10**9)
def nz(s):
    s=unicodedata.normalize('NFKD',s or ''); s=''.join(c for c in s if not unicodedata.combining(c)).lower(); return re.sub(r'[^a-z0-9 ]',' ',s).split()
key=lambda s:' '.join(nz(s))
C=json.JSONDecoder().raw_decode(open('/home/claude/repo/data/katalog.js').read().split('=',1)[1])[0]
P={}
for p in C['people']:
    for n in set(p['n'].values()): P.setdefault(key(n),p['id'])
A={'rembrandt van rijn':'rembrandt','vincent van gogh':'vincent van gogh','hilaire germain edgar degas':'edgar degas','auguste renoir':'pierre auguste renoir','joseph mallord william turner':'j m w turner','goya francisco de goya y lucientes':'francisco goya','francisco de goya':'francisco goya','jacopo tintoretto':'tintoretto','el greco domenikos theotokopoulos':'el greco','utagawa hiroshige':'hiroshige','ando hiroshige':'hiroshige','katsushika hokusai':'hokusai','sir anthony van dyck':'anthony van dyck','sir peter paul rubens':'peter paul rubens','james mcneill whistler':'james mcneill whistler','titian tiziano vecellio':'titian'}
def find(n):
    k=key(n); return P.get(k) or P.get(A.get(k,'~'))
out=[]
# NGA
im={}
for r in csv.DictReader(open('NationalGalleryOfArt_opendata_main_data_published_images.csv',encoding='utf8')):
    if r['openaccess']=='1' and r['viewtype']=='primary': im[r['depictstmsobjectid']]=r
n=0
for r in csv.DictReader(open('NationalGalleryOfArt_opendata_main_data_objects.csv',encoding='utf8')):
    i=im.get(r['objectid']); 
    if not i: continue
    p=find(r['attribution']); n+=1
    if p: out.append(dict(s='nga',id=r['objectid'],p=p,t=r['title'],y=r['endyear'],y0=r['beginyear'],cl=r['classification'],med=r['medium'],src=i['uuid'],w=int(i['width'] or 0),h=int(i['height'] or 0)))
print('NGA open',n)
n=0
for r in csv.DictReader(open('ClevelandMuseumArt_openaccess_master_data.csv',encoding='utf-8-sig')):
    if r['share_license_status']!='CC0' or not r['image_web']: continue
    n+=1; a=re.sub(r'\s*\(.*','',r['creators'] or '').strip(); p=find(a)
    if p: out.append(dict(s='cma',id=r['id'],p=p,t=r['title'],y=r['creation_date_latest'],y0=r['creation_date_earliest'],cl=r['type'],med=r['technique'],src=r['image_web'],acc=r['accession_number'],w=0,h=0,url=r['url']))
print('CMA open',n)
n=0
for r in csv.DictReader(open('metmuseum_openaccess_master_MetObjects.csv',encoding='utf-8-sig')):
    if r['Is Public Domain']!='True': continue
    n+=1; a=r['Artist Display Name'].split('|')[0]; p=find(a)
    if p and not r['Artist Prefix'].split('|')[0].strip(): out.append(dict(s='met',id=r['Object ID'],p=p,t=r['Title'],y=r['Object End Date'],y0=r['Object Begin Date'],cl=r['Classification'] or r['Object Name'],med=r['Medium'],hl=r['Is Highlight'],wd=r['Object Wikidata URL'],tg=r['Tags'],src=''))
print('MET open',n)
json.dump(out,open('/tmp/m.json','w'))
print(len(out),collections.Counter(o['s'] for o in out),'sanatci',len({o['p'] for o in out}))
print(collections.Counter((o['s'],o['cl']) for o in out).most_common(40))
c=collections.Counter(o['p'] for o in out); print(c.most_common(40))
for f in('MuseumofModernArt_collection_main_Artworks.csv','tategallery_collection_master_artwork_data.csv'):
    q=collections.Counter()
    for r in csv.DictReader(open(f,encoding='utf-8-sig')):
        a=r.get('Artist') or ' '.join(reversed((r.get('artist')or'').split(', '))); u=r.get('ImageURL') or r.get('thumbnailUrl')
        p=find(a)
        if p and u: q[p]+=1
    print(f,sum(q.values()),len(q),[q.get('p:'+x) for x in('jean-michel-basquiat','keith-haring','banksy','andy-warhol','pablo-picasso')])
