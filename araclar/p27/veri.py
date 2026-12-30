"""araclar/p27/*.txt -> data/sozluk.js  (sozluk, fiiller, okuma metinleri). Hata bulursa durur."""
import json,re,os,sys,collections
D=os.path.dirname(os.path.abspath(__file__)); err=[]; warn=[]
rd=lambda f:open(D+'/'+f,encoding='utf8').read().strip().split('\n')
nz=lambda s:s.replace('’',"'")
IM={}
for l in rd('gorsel.txt'):
    t,p,d=l.split('|'); IM[t]=(int(p),[x for x in d.split(';') if x])
# le/la sorusunda kullanilmaz: iki cinsiyeti de olan meslek adlari
EPI={'graphiste','architecte','photographe','élève',"critique d'art",'mécène'}
TH=[];W=[];ids=set()
for f in ('t1.txt','t2.txt','t3.txt','t4.txt'):
    for l in rd(f):
        if l.startswith('# '):
            i,tr,fr,en,c=l[2:].split('|'); TH.append({'id':i,'n':[tr,fr,en],'c':c}); continue
        p=l.split('|')
        if len(p)!=9: err.append('alan '+str(len(p))+': '+l); continue
        fr,g,en,tr,lv,df,xf,xt,xe=p
        if fr in ids: err.append('tekrar '+fr)
        ids.add(fr)
        if g not in('m','f','a','mp','fp'): err.append('cins '+l)
        n=len(re.findall(r"(?<![\wÀ-ÿœ-])"+re.escape(fr)+r"(?![\wÀ-ÿœ-])",xf,re.I))
        if n!=1: err.append(f'ornekte {n} kez: {fr} -> {xf}')
        if re.search(r"(?<![\wÀ-ÿœ])"+re.escape(fr)+r"(?![\wÀ-ÿœ])",df,re.I): err.append('tanimda gecti '+fr)
        w={'f':fr,'g':g,'e':en,'t':tr,'l':int(lv),'d':df,'x':[xt,xf,xe],'h':TH[-1]['id']}
        if fr in EPI: w['ep']=1
        if not re.search(r'\b'+re.escape(en.split(' (')[0])+r'\b',xe,re.I): warn.append('EN '+en+' -> '+xe)
        if fr in IM:
            w['p'],w['pd']=IM[fr]
            if not w['pd']: del w['pd']
        W.append(w)
for t,(p,d) in IM.items():
    if t not in ids: err.append('gorsel terimi yok '+t)
    for x in d:
        if x not in ids: err.append('celdirici yok '+t+' '+x)
    if d and len(d)!=3: err.append('celdirici sayisi '+t)
for lg in 'te':
    c=collections.Counter(w[lg] for w in W)
    for k,v in c.items():
        if v>1: warn.append(f'ayni karsilik {lg}: {k}')
V=[]
for l in rd('fiil.txt'):
    p=l.split('|')
    if len(p)!=18: err.append('fiil '+str(len(p))+l); continue
    if len(re.findall(r'\b'+p[0]+r'\b',p[15]))!=1: err.append('fiil ornek '+p[0]+p[15])
    V.append({'f':p[0],'e':p[1],'t':p[2],'c':p[3:7],'ct':p[7:11],'ce':p[11:15],'x':[p[16],p[15],p[17]]})
mz=json.loads(re.search(r'window\.MUZELER=(\[.*\])',open(D+'/../../data/muzeler.js',encoding='utf8').read(),re.S).group(1))
MZ={w['k'] for m in mz for r in m['r'] for w in r['w']}
R=[]
for f in ('m1.txt','m2.txt','m3.txt'):
    for l in rd(f):
        if l[0]=='@':
            k,lv,fr,tr,en=l[1:].split('|'); R.append({'k':k,'l':int(lv),'n':[tr,fr,en],'x':[0,0,0],'q':[]})
            if k not in MZ: err.append('eser yok '+k)
        elif l[:3] in('T: ','F: ','E: '): R[-1]['x']['TFE'.index(l[0])]=l[3:]
        elif l[:3]=='Q: ':
            p=l[3:].split('|')
            if len(p)!=11: err.append('soru '+str(len(p))+l); continue
            if p[8] not in R[-1]['x'][1]: err.append('kanit yok: '+p[8])
            if len(set(p[3:8]))!=5: err.append('ayni sik '+l)
            R[-1]['q'].append({'q':[p[1],p[0],p[2]],'o':p[3:8],'v':p[8],'w':[p[9],p[10]]})
        else: err.append('satir '+l[:60])
for r in R:
    if len(r['q'])!=4 or 0 in r['x']: err.append('eksik '+r['k'])
    s=[len(re.findall(r'[.!?](?: |$)',x)) for x in r['x']]
    if len(set(s))>1: warn.append(f"cumle sayisi {r['k']} {s}")
print('\n'.join('UYARI '+x for x in warn)); print('\n'.join('HATA '+x for x in err))
c=collections.Counter(w['h'] for w in W); print(dict(c)); print(len(W),'terim',len(V),'fiil',len(R),'metin',sum(len(r['q']) for r in R),'soru',sum('p' in w for w in W),'gorsel',sum('pd' in w for w in W),'gorsel sorusu')
if err: sys.exit(1)
open(D+'/../../data/sozluk.js','w',encoding='utf8').write('window.SOZLUK='+json.dumps({'th':TH,'w':W,'v':V,'r':R},ensure_ascii=False,separators=(',',':'))+';\n')
