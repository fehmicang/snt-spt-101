"""Parti 14: merge contemporary works/people/groups into data/katalog.js and write data14.json (clusters, hints, thumbs, yt) for learn26.js"""
import json,sys,urllib.parse,re
sys.path.insert(0,'/home/claude/w/p14')
from works14 import W,RETAG
from people14 import P
from hints14 import H
from groups14 import NEWG,S,FEMALE
from clusters14 import CL,THUMBS
REPO='/home/claude/snt-spt-101'
kp=REPO+'/data/katalog.js'
s=open('/home/claude/w/p14/katalog.orig.js',encoding='utf8').read(); C=json.loads(s[s.index('=')+1:].rstrip().rstrip(';'))
EW={w['id']:w for w in C['works']}; EP={p['id']:p for p in C['people']}; G=C['groups']
def fp(f,w=1200): return 'https://commons.wikimedia.org/wiki/Special:FilePath/'+urllib.parse.quote(f.replace(' ','_'))+f'?width={w}'
def per(y): return 'postwar' if y<1980 else 'contemporary'
RT={'europe':'r-europe','namerica':'r-namerica','americas':'r-latam','asia':'r-fareast','africa':'r-africa','anatolia':'r-anatolia','islam':'r-islam','oceania':'r-other','world':None}
FIELD={'concept':'sculpture','sculpture':'sculpture','painting':'painting','print':'painting','photo':'photo','newmedia':'newmedia','performance':'performance'}
# groups
for g,v in NEWG.items():
    G[g]=dict(k='movement',o=v['o'],y=v['y'],n=v['n'],s=v['s'])
for g,v in S.items():
    G[g]['s']=v
# people
for slug,(n,role,f,by) in P.items():
    pid='p:'+slug; assert pid not in EP,pid
    p={'id':pid,'n':{'tr':n,'fr':n,'en':n},'w':[],'g':[],'m':[],'by':by,'y':None,'role':role}
    if f: p['f']=1
    C['people'].append(p); EP[pid]=p
for slug in FEMALE:
    if 'p:'+slug in EP: EP['p:'+slug]['f']=1
# works
YT={}
for (key,src,en,tr,fr,y,cre,grp,m,r,lv,pl,yt) in W:
    wid='w:'+key; assert wid not in EW,wid
    w={'id':wid,'t':{'en':en,'tr':tr,'fr':fr},'y':y,'yp':1,'m':m,'r':r,'g':[per(y)]+grp,'lv':lv,'q':[],'src':wid,'c':['p:'+c for c in cre]}
    if pl: w['pl']={'en':pl,'tr':pl,'fr':pl}
    if src.startswith('wk:'): w['wk']=src[3:]
    else:
        f=src[2:]; w['img']={'src':fp(f),'link':'https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(f.replace(' ','_')),'from':'Wikimedia Commons','credit':'Photo: Wikimedia Commons'}
    tp=[per(y)]+grp+[FIELD.get(m,'sculpture')]
    if m=='performance' or 'perfart' in grp: tp.append('performance')
    if 'videoart' in grp or 'netart' in grp: tp.append('newmedia')
    if RT.get(r): tp.append(RT[r])
    w['tp']=sorted(set(tp),key=tp.index)
    if any(EP['p:'+c].get('f') for c in cre): w['women']=1
    if yt: YT[wid]=yt
    C['works'].append(w); EW[wid]=w
    for c in cre:
        p=EP['p:'+c]; p['w'].append(wid)
        for g in [per(y)]+grp:
            if g not in p['g']: p['g'].append(g)
        if m not in p['m']: p['m'].append(m)
        p['y']=p['y'] or y
# retag existing
for wid,grp in RETAG.items():
    w=EW[wid]
    for g in grp:
        if g not in w['g']: w['g'].append(g)
        if w.get('tp') is not None and g not in w['tp']: w['tp'].append(g)
    for c in (w.get('c') or []):
        p=EP[c]
        for g in grp:
            if g not in p['g']: p['g'].append(g)
fp_=EW['w:the-floating-piers']; fp_['c']=['p:christo-and-jeanne-claude']; fp_.pop('cu',None)
if 'w:the-floating-piers' not in EP['p:christo-and-jeanne-claude']['w']: EP['p:christo-and-jeanne-claude']['w'].append('w:the-floating-piers')
YT['w:the-floating-piers']='h9KMY970tXk'
YT.update({'w:spiral-jetty':'xWd_YGHjWKM','w:the-artist-is-present':'xlf68X2qEpM','w:ikb-191':'N5_BsyKNu0M','w:electric-dress':'1xCg79GrWaM','w:i-like-america-and-america-likes-me':'iLh6PlrFEPQ'})
# YouTube search terms for performance / video / time-based works (search link, never breaks)
YS={}
for w in C['works']:
    if any(g in (w.get('g') or []) for g in ['perfart','videoart','fluxus','gutai']) or w['m'] in ('performance','newmedia'):
        n=EP[w['c'][0]]['n']['en'] if w.get('c') else ''
        YS[w['id']]=(w['t']['en']+' '+n).strip()
# people videos (cluster slides)
YTP={'p:robert-smithson':'xWd_YGHjWKM','p:nam-june-paik':'yMUJB5aFvdo','p:yoko-ono':'-Y7R7WmdyXI','p:joseph-beuys':'iLh6PlrFEPQ','p:marina-abramovic':'xlf68X2qEpM',
     'p:christo-and-jeanne-claude':'h9KMY970tXk','p:yves-klein':'N5_BsyKNu0M','p:jean-tinguely':'6dgGu2w3Qvo','p:martha-rosler':'oDUDzSDA8q0','p:atsuko-tanaka':'1xCg79GrWaM'}
# clusters
out=[]
for c in CL:
    c=dict(c); kind=c.pop('kind',None); ring=c.pop('ring',None)
    for a in c['a']: assert 'p:'+a in EP,(c['id'],a)
    for a,wid in c['sig'].items(): assert wid in EW,(c['id'],wid)
    assert c['rep'] in EW,(c['id'],c['rep'])
    if kind: c['kind']=kind
    if ring: c['ring']=ring
    out.append(c)
thumbs={}
for cid,f in THUMBS.items():
    if f: thumbs[cid]=fp(f,800)
hints={'p:'+k:{'h':{'tr':v[0],'fr':v[1],'en':v[2]},'f':{'tr':v[3],'fr':v[4],'en':v[5]}} for k,v in H.items()}
for k in hints: assert k in EP,k
D={'clusters':out,'hints':hints,'thumbs':thumbs,'yt':YT,'ytp':YTP,'ys':YS}
json.dump(D,open('/home/claude/w/p14/data14.json','w',encoding='utf8'),ensure_ascii=False)
open(kp,'w',encoding='utf8').write('window.CATALOG_DATA='+json.dumps(C,ensure_ascii=False,separators=(',',':'))+';\n')
print('works',len(C['works']),'people',len(C['people']),'groups',len(G),'clusters',len(out),'yt',len(YT),'ys',len(YS))
