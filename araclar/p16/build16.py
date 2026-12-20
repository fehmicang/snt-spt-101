"""Parti 16: design & graphics -> data/katalog.js (works, people, groups) + data16.json (clusters, notes, thumbs, types)"""
import json,sys,urllib.parse
sys.path.insert(0,'/home/claude/w/p16')
from works16 import W,RETAG,CUL
from people16 import P
from groups16 import G as NG
from clusters16 import CL
REPO='/home/claude/snt-spt-101'
s=open('/home/claude/w/p16/orig/katalog.js',encoding='utf8').read(); C=json.loads(s[s.index('=')+1:].rstrip().rstrip(';'))
EW={w['id']:w for w in C['works']}; EP={p['id']:p for p in C['people']}; G=C['groups']
def fp(f,w=1200): return 'https://commons.wikimedia.org/wiki/Special:FilePath/'+urllib.parse.quote(f.replace(' ','_'))+f'?width={w}'
def per(y): return 'ancient' if y<500 else 'medieval' if y<1400 else 'renaissance' if y<1600 else 'baroque' if y<1750 else 'c19' if y<1900 else 'modern' if y<1945 else 'postwar' if y<1980 else 'contemporary'
RT={'europe':'r-europe','namerica':'r-namerica','americas':'r-namerica','asia':'r-fareast','africa':'r-africa','anatolia':'r-anatolia','middleeast':'r-islam'}
RPER={'d-isl':{'timuridbk':'timurid'},'d-easia':{}}
LG=('tr','fr','en')
for g,(o,y,n,d) in NG.items():
    assert g not in G,g
    G[g]={'k':'smov','o':o,'y':y,'yr':f'{y[0]}–{y[1]}','art':'design','n':dict(zip(LG,n)),'s':dict(zip(LG,d))}
for slug,(tr,fr,en,by,f) in P.items():
    pid='p:'+slug; assert pid not in EP,pid
    p={'id':pid,'n':{'tr':tr,'fr':fr,'en':en},'w':[],'g':[],'m':['design'],'by':by,'y':None,'role':'designer'}
    if f: p['f']=1
    C['people'].append(p); EP[pid]=p
NOTES={}; TYS={}
for (key,en,tr,fr,y,cre,grp,r,lv,ty,pl,cul,nt,f) in W:
    wid='w:'+key; assert wid not in EW,wid
    gg=[per(y),grp]
    if grp=='d-isl' and r in ('anatolia',) : gg.append('ot-classic' if y<1700 else 'ot-late') if y>=1450 else None
    if cul=='timuridbk': gg.append('timurid')
    w={'id':wid,'t':{'en':en,'tr':tr,'fr':fr},'y':y,'m':'design','r':r,'g':gg,'lv':lv,'q':[],'src':wid,
       'img':{'src':fp(f),'link':'https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(f.replace(' ','_')),'from':'Wikimedia Commons','credit':'Image: Wikimedia Commons'}}
    if y<1800: w['yp']=1
    if cre: w['c']=['p:'+c for c in cre]
    else: w['cu']=CUL[cul][2]; w['cul']=dict(zip(LG,CUL[cul]))
    if pl: w['pl']={'en':pl,'tr':pl,'fr':pl}
    tp=list(gg)+['design']+([RT[r]] if r in RT else [])+(['r-islam'] if grp=='d-isl' and 'r-islam' not in [RT.get(r)] else [])
    w['tp']=list(dict.fromkeys(tp)); w['ty']=ty
    NOTES[wid]=dict(zip(LG,nt)); TYS[wid]=ty
    C['works'].append(w); EW[wid]=w
    for c in cre:
        p=EP['p:'+c]; p['w'].append(wid)
        if 'design' not in p['m']: p['m'].append('design')
        for g in gg:
            if g not in p['g']: p['g'].append(g)
        p['y']=p['y'] or y
for wid,(g,nt) in RETAG.items():
    w=EW[wid]
    if g not in w['g']: w['g'].append(g)
    if w.get('tp') is not None and g not in w['tp']: w['tp'].append(g)
    for c in (w.get('c') or []):
        if g not in EP[c]['g']: EP[c]['g'].append(g)
out=[]; thumbs={}
for c in CL:
    c=dict(c); c['kind']='trad'; c['br']='design'; c['a']=[]; c['sig']={}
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
D={'clusters':out,'notes':NOTES,'thumbs':thumbs,'ty':TYS}
json.dump(D,open('/home/claude/w/p16/data16.json','w',encoding='utf8'),ensure_ascii=False)
open(REPO+'/data/katalog.js','w',encoding='utf8').write('window.CATALOG_DATA='+json.dumps(C,ensure_ascii=False,separators=(',',':'))+';\n')
print('works',len(C['works']),'people',len(C['people']),'groups',len(G),'clusters',len(out),'notes',len(NOTES))
