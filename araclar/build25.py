import sys,re,json,os,collections
src,outdir=sys.argv[1:3]
h=open(src,encoding='utf8').read()
j=open('learn25.js',encoding='utf8').read()
m='/* ================= boot ================= */'; assert h.count(m)==1
h=h.replace(m,j+'\n'+m)
h=re.sub(r"APP_VER='v\d+'","APP_VER='v25'",h,count=1)
L=h.split('\n')
def take(prefix):
    i=next(i for i,s in enumerate(L) if s.startswith(prefix)); s=L[i]; body=s[s.index('=')+1:].rstrip()
    assert body.endswith(';'); return i,body[:-1]
os.makedirs(outdir+'/data',exist_ok=True)
for f in os.listdir(outdir+'/data'): os.remove(outdir+'/data/'+f)
# catalog
i,body=take('const CATALOG=')
open(outdir+'/data/katalog.js','w',encoding='utf8').write('window.CATALOG_DATA='+body+';\n')
L[i]='const CATALOG=window.CATALOG_DATA;'
# bank split by field
i,body=take('const BANK_EXPORT=')
b=json.loads(body); qs=b.pop('questions')
keys=['architecture','sculpture','painting','design','music','literature','performance','cinema','animation','photo','tvradio','newmedia','comics','videogames']
TR={'architecture':'mimari','sculpture':'heykel','painting':'resim','design':'tasarim','music':'muzik','literature':'edebiyat','performance':'sahne','cinema':'sinema','animation':'animasyon','photo':'fotograf','tvradio':'radyotv','newmedia':'yenimedya','comics':'cizgiroman','videogames':'oyun','genel':'genel'}
parts=collections.OrderedDict()
for q in qs:
    k=next((k for k in keys if k in (q.get('topics') or [])),'genel'); parts.setdefault(TR[k],[]).append(q)
names=[]
for n,arr in parts.items():
    fn=f'sorular-{n}.js'; names.append(fn)
    open(outdir+'/data/'+fn,'w',encoding='utf8').write('window.BANKP=(window.BANKP||[]).concat('+json.dumps(arr,ensure_ascii=False,separators=(',',':'))+');\n')
L[i]='const BANK_EXPORT=Object.assign('+json.dumps(b)+',{questions:window.BANKP||[]});'
h='\n'.join(L)
tags=''.join(f'<script src="data/{f}?v=25"></script>' for f in ['katalog.js']+names)
k=h.index('<script>'); h=h[:k]+tags+'\n'+h[k:]
open(outdir+'/index.html','w',encoding='utf8').write(h)
for f in sorted(os.listdir(outdir+'/data'))+['../index.html']:
    p=outdir+'/data/'+f; print(f, os.path.getsize(p), {n:len(a) for n,a in parts.items()}.get(f[8:-3],''))
