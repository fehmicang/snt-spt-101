"""Parti 15: world sculpture traditions -> data/katalog.js (works, people, groups) + data15.json (tradition clusters, notes, thumbs)"""
import json,sys,urllib.parse
sys.path.insert(0,'/home/claude/w/p15')
from works15 import W,RETAG,CUL
from people15 import P
from groups15 import G as NG
from clusters15 import CL
REPO='/home/claude/snt-spt-101'
PK=dict(l.rstrip('\n').split('\t') for l in open('/home/claude/w/p15/picks15.tsv',encoding='utf8'))
s=open('/home/claude/w/p15/orig/katalog.js',encoding='utf8').read(); C=json.loads(s[s.index('=')+1:].rstrip().rstrip(';'))
EW={w['id']:w for w in C['works']}; EP={p['id']:p for p in C['people']}; G=C['groups']
def fp(f,w=1200): return 'https://commons.wikimedia.org/wiki/Special:FilePath/'+urllib.parse.quote(f.replace(' ','_'))+f'?width={w}'
def per(y): return 'ancient' if y<500 else 'medieval' if y<1400 else 'renaissance' if y<1600 else 'baroque' if y<1750 else 'c19'
RT={'europe':'r-europe','americas':'r-latam','asia':'r-fareast','africa':'r-africa','anatolia':'r-anatolia','southasia':'r-southasia'}
LG=('tr','fr','en')
for g,(o,y,n,d) in NG.items():
    assert g not in G,g
    G[g]={'k':'smov','o':o,'y':y,'art':'sculpture','n':dict(zip(LG,n)),'s':dict(zip(LG,d))}
for slug,(tr,fr,en,by) in P.items():
    pid='p:'+slug; assert pid not in EP,pid
    p={'id':pid,'n':{'tr':tr,'fr':fr,'en':en},'w':[],'g':[],'m':['sculpture'],'by':by,'y':None,'role':'sculptor'}
    C['people'].append(p); EP[pid]=p
NOTES={}; MATS={}
for (key,en,tr,fr,y,cre,grp,r,lv,mat,pl,cul,nt) in W:
    wid='w:'+key; assert wid not in EW,wid
    f=PK[key]
    w={'id':wid,'t':{'en':en,'tr':tr,'fr':fr},'y':y,'yp':1,'m':'sculpture','r':r,'g':[per(y)]+grp,'lv':lv,'q':[],'src':wid,
       'img':{'src':fp(f),'link':'https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(f.replace(' ','_')),'from':'Wikimedia Commons','credit':'Photo: Wikimedia Commons'}}
    if cre: w['c']=['p:'+c for c in cre]
    else: w['cu']=CUL[cul][2]
    w['cul']=dict(zip(LG,CUL[cul]))
    if pl: w['pl']={'en':pl,'tr':pl,'fr':pl}
    tp=[per(y)]+grp+['sculpture']+([RT[r]] if r in RT else [])
    w['tp']=list(dict.fromkeys(tp)); w['mat']=mat
    NOTES[wid]=dict(zip(LG,nt))
    C['works'].append(w); EW[wid]=w
    for c in cre:
        p=EP['p:'+c]; p['w'].append(wid)
        for g in [per(y)]+grp:
            if g not in p['g']: p['g'].append(g)
        p['y']=p['y'] or y
for wid,(g,cul,nt) in RETAG.items():
    w=EW[wid]
    if g not in w['g']: w['g'].append(g)
    if w.get('tp') is not None and g not in w['tp']: w['tp'].append(g)
    w['cul']=dict(zip(LG,CUL[cul]))
    if nt: NOTES[wid]=dict(zip(LG,nt))
    for c in (w.get('c') or []):
        if g not in EP[c]['g']: EP[c]['g'].append(g)
# Discobolus: Myron is now a person
d=EW['w:discobolus']; d['c']=['p:myron']; d.pop('cu',None); EP['p:myron']['w'].append('w:discobolus'); EP['p:myron']['g']+=['ancient','s-gre']; EP['p:myron']['y']=-450
# clusters
out=[]; thumbs={}
for c in CL:
    c=dict(c); c['kind']='trad'; c['br']='sculpture'; c['a']=[]; c['sig']={}
    c['n']=G[c['g']]['n']
    for wid in c['core']+[c['rep']]: assert wid in EW,(c['id'],wid)
    pool=[w for w in C['works'] if c['g'] in w['g'] and (w.get('img') or w.get('wk'))]
    rest=sorted([w for w in pool if w['id'] not in c['core']],key=lambda w:(w.get('lv',3),w['y']))
    k=max(3,min(10,round(len(rest)*0.45))) if len(rest)>4 else len(rest)
    c['w2']=[w['id'] for w in rest[:k]]; c['w3']=[w['id'] for w in rest[k:]]
    rw=EW[c['rep']]
    if rw.get('img'): thumbs[c['id']]=rw['img']['src'].replace('width=1200','width=800')
    out.append(c)
    print(c['id'],len(c['core']),len(c['w2']),len(c['w3']))
D={'clusters':out,'notes':NOTES,'thumbs':thumbs,'mat':{w['id']:w['mat'] for w in C['works'] if w.get('mat')}}
json.dump(D,open('/home/claude/w/p15/data15.json','w',encoding='utf8'),ensure_ascii=False)
open(REPO+'/data/katalog.js','w',encoding='utf8').write('window.CATALOG_DATA='+json.dumps(C,ensure_ascii=False,separators=(',',':'))+';\n')
print('works',len(C['works']),'people',len(C['people']),'groups',len(G),'clusters',len(out),'notes',len(NOTES))
