"""Parti 15 questions (k-01..k-07) -> data/sorular-*.js; updates work q/src in data/katalog.js"""
import json,random,collections,sys,os
sys.path.insert(0,'/home/claude/w/p15')
random.seed(15)
from qhand15 import QS as HAND
from works15 import W as NEWW, RETAG
from groups15 import G as NG, NEAR, MAT
REPO='/home/claude/snt-spt-101'
kp=REPO+'/data/katalog.js'
s=open(kp,encoding='utf8').read(); C=json.loads(s[s.index('=')+1:].rstrip().rstrip(';'))
EW={w['id']:w for w in C['works']}; EP={p['id']:p for p in C['people']}; G=C['groups']
D15=json.load(open('/home/claude/w/p15/data15.json',encoding='utf8')); NOTES=D15['notes']
LG=['tr','fr','en']
NEWIDS=['w:'+x[0] for x in NEWW]; OLDIDS=list(RETAG)
ALL=NEWIDS+OLDIDS
def gname(g,lg): return G[g]['n'][lg]
def gdesc(g,lg): return (G[g].get('s') or {}).get(lg,'')
def wt(w,lg): return w['t'][lg]
def cname(w,lg):
    if w.get('c'): return ' & '.join(EP[c]['n'][lg] for c in w['c'])
    return (w.get('cul') or {}).get(lg) or w.get('cu','')
def ys(y,lg): return y if y>=0 else {'tr':f'MÖ {-y}','fr':f'{-y} av. J.-C.','en':f'{-y} BC'}[lg]
def yy(w,lg):
    y=w['y']; s=ys(y,lg) if y<0 else str(y)
    return ({'tr':'yaklaşık ','fr':'vers ','en':'c. '}[lg]+str(s)) if w.get('yp') else str(s)
def wexp(w,lg):
    t,n,y=wt(w,lg),cname(w,lg),yy(w,lg)
    return {'tr':f"Eser: '{t}' ({y}), {n}.",'fr':f"C'est « {t} » ({n}, {y}).",'en':f"This is '{t}' ({n}, {y})."}[lg]
def note(w,lg): return (NOTES.get(w['id']) or {}).get(lg,'')
def grp(w): return next((g for g in w['g'] if g in NG),None)
RT={'europe':'r-europe','americas':'r-latam','asia':'r-fareast','africa':'r-africa','anatolia':'r-anatolia','southasia':'r-southasia'}
def topics(w):
    t=list(w.get('tp') or w['g'])
    for x in ['sculpture']+([RT[w['r']]] if w['r'] in RT else [])+[grp(w)]:
        if x and x not in t: t.append(x)
    return t
def roman(n):
    v=[(1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]; o=''
    for a,b in v:
        while n>=a: o+=b; n-=a
    return o
def cent(y): return -(((-y)-1)//100+1) if y<0 else (max(1,y)-1)//100+1
def clab(c,lg):
    n=abs(c); b=c<0
    if lg=='tr': return (f'MÖ {n}. yüzyıl' if b else f'{n}. yüzyıl')
    if lg=='fr': return f'{roman(n)}e siècle'+(' av. J.-C.' if b else '')
    s='th' if 10<=n%100<=20 else {1:'st',2:'nd',3:'rd'}.get(n%10,'th'); return f'{n}{s} century'+(' BC' if b else '')
T0=1797900000000; cnt=collections.Counter(); OUT=[]
def base(pref,w,level,**k):
    i=cnt[pref]; cnt[pref]+=1
    q={'type':'identify','level':level,'year':w['y'],'era':{'tr':clab(cent(w['y']),'tr'),'fr':clab(cent(w['y']),'fr'),'en':clab(cent(w['y']),'en')},'region':w['r'],'medium':'sculpture',
       'tags':list(w['g']),'topics':topics(w),'search':{'commons':w.get('wk',''),'wiki':{'en':w.get('wk','')}},'id':f'{pref}-{i}','t':T0+len(OUT),'refs':[w['id']]}
    if w.get('wk'): q['look']=w['wk']
    if w.get('img'): q['img']=w['img']
    if w['src']!=w['id']: q['ik']=w['src']
    q.update(k); return q
def opts4(ans,dist):
    a=random.randrange(4); return dist[:a]+[ans]+dist[a:],a
def add(q,w):
    OUT.append(q)
    if w is not None:
        w.setdefault('q',[]).append(q['id'])
        if w['src']==w['id']: w['src']=q['id']
def detail(w,lg):
    n=note(w,lg); return [n] if n else []
# ---------- k-01: which tradition / period (image) — every new and retagged work
WHICHQ={'tr':'Bu heykel hangi geleneğe ya da döneme ait?','fr':'À quelle tradition ou à quelle période appartient cette sculpture ?','en':'Which tradition or period does this sculpture belong to?'}
for wid in ALL:
    w=EW[wid]; g=grp(w); dist=random.sample(NEAR[g],3); o,a=opts4(g,dist)
    q=base('k-01',w,w.get('lv',2),answer=a,gk='trad15')
    for lg in LG: q[lg]={'q':WHICHQ[lg],'opts':[gname(x,lg) for x in o],'exp':wexp(w,lg)+' '+gdesc(g,lg),'detail':detail(w,lg)}
    add(q,w)
# ---------- k-02: who made it (named sculptors)
NP=['p:'+x for x in ['thutmose','myron','polykleitos','phidias','praxiteles','lysippos','leochares','tori-busshi','unkei','kaikei','gislebertus','master-mateo','naumburg-master','nicola-pisano','giovanni-pisano','claus-sluter','michael-pacher','tilman-riemenschneider','peter-vischer','juan-martinez-montanes','gregorio-fernandez','alonso-cano','pedro-de-mena','francisco-salzillo','aleijadinho']]
OLDSC=[p['id'] for p in C['people'] if p['role']=='sculptor' and p['id'] not in NP and any(g in ('s-ren','s-bar','s-neo') for g in p['g'])]
WHO={'tr':'Bu heykeli kim yaptı?','fr':'Qui a réalisé cette sculpture ?','en':'Who made this sculpture?'}
def who_dist(w):
    cre=set(w['c']); g=grp(w)
    same=[p for p in NP if p not in cre and g in EP[p]['g']]
    near=[p for p in NP if p not in cre and p not in same and abs((EP[p]['y'] or 0)-w['y'])<400]
    pool=same+near
    if g in ('s-goth','s-ibe'): pool+= [p for p in OLDSC if p not in pool]
    if len(pool)<3: pool+=[p for p in sorted(NP,key=lambda p:abs((EP[p]['y'] or 0)-w['y'])) if p not in cre and p not in pool][:6]
    pick=random.sample(same,min(2,len(same))); rest=[p for p in pool if p not in pick]
    pick+=random.sample(rest,3-len(pick)); return pick
for wid in NEWIDS+['w:discobolus']:
    w=EW[wid]
    if not w.get('c'): continue
    dist=who_dist(w); o,a=opts4(w['c'][0],dist)
    q=base('k-02',w,min(6,w.get('lv',2)+1),who=1,answer=a)
    for lg in LG: q[lg]={'q':WHO[lg],'opts':[EP[x]['n'][lg] for x in o],'exp':wexp(w,lg),'detail':detail(w,lg)}
    add(q,w)
# ---------- k-03: true / false (tradition / century / creator)
for i,wid in enumerate(NEWIDS):
    if i%3==2 and not EW[wid].get('c'): continue
    w=EW[wid]; g=grp(w); truth=random.random()<0.5
    k=['grp','cent','cre'][i%3] if (i%3!=2 or w.get('c')) else 'grp'
    if k=='cent' and w['y']<-3000: k='grp'
    q=base('k-03',w,w.get('lv',2),type='tf',pre=1,pk=k)
    if k=='grp':
        gg=g if truth else random.choice(NEAR[g])
        st={lg:{'tr':f"Bu heykel şu gelenek ya da döneme aittir: {gname(gg,'tr')}.",'fr':f"Cette sculpture relève de : {gname(gg,'fr')}.",'en':f"This sculpture belongs to: {gname(gg,'en')}."}[lg] for lg in LG}
    elif k=='cent':
        c=cent(w['y']); cc=c if truth else random.choice([x for x in (c-2,c-1,c+1,c+2) if x!=0 and x<=20])
        st={lg:{'tr':f"Bu heykel {clab(cc,'tr')}da yapıldı.",'fr':f"Cette sculpture date du {clab(cc,'fr')}.",'en':f"This sculpture was made in the {clab(cc,'en')}."}[lg] for lg in LG}
    else:
        p=w['c'][0] if truth else who_dist(w)[0]
        st={lg:{'tr':f"Bu heykeli {EP[p]['n']['tr']} yaptı.",'fr':f"Cette sculpture est de {EP[p]['n']['fr']}.",'en':f"This sculpture is by {EP[p]['n']['en']}."}[lg] for lg in LG}
    q['answer']=truth
    for lg in LG:
        pre={'tr':'Doğru.' if truth else 'Yanlış.','fr':'Vrai.' if truth else 'Faux.','en':'True.' if truth else 'False.'}[lg]
        q[lg]={'q':st[lg],'exp':pre+' '+wexp(w,lg),'detail':detail(w,lg)}
    add(q,w)
# ---------- k-04: which century (image)
CQ={'tr':'Bu heykel hangi yüzyılda yapıldı?','fr':'De quel siècle date cette sculpture ?','en':'In which century was this sculpture made?'}
for wid in random.sample(NEWIDS,len(NEWIDS)):
    w=EW[wid]
    if w['y']<-3000 or cnt['k-04']>=100: continue
    c=cent(w['y']); cand=[x for x in (c-3,c-2,c-1,c+1,c+2,c+3) if x!=0 and x<=21]
    dist=random.sample(cand,3); o,a=opts4(c,dist)
    q=base('k-04',w,min(6,w.get('lv',2)+1),answer=a,gk='cent15')
    for lg in LG: q[lg]={'q':CQ[lg],'opts':[clab(x,lg) for x in o],'exp':wexp(w,lg),'detail':detail(w,lg)}
    add(q,w)
# ---------- k-05: material (image)
STONEY={'stone','limestone','marble','jade'}
MQ={'tr':'Bu heykel hangi malzemeden yapıldı?','fr':'En quel matériau cette sculpture est-elle faite ?','en':'What material is this sculpture made of?'}
MX={'tr':'Malzeme','fr':'Matériau','en':'Material'}
for wid in random.sample(NEWIDS,len(NEWIDS)):
    w=EW[wid]; m=w.get('mat')
    if not m or m=='mixed' or cnt['k-05']>=100: continue
    excl={m}|(STONEY if m=='stone' else {'stone'} if m in STONEY else set())
    if m=='bronze': excl|={'gold'}
    cand=[x for x in ['marble','bronze','clay','wood','stone','ivory','gold','limestone'] if x not in excl]
    dist=random.sample(cand,3); o,a=opts4(m,dist)
    q=base('k-05',w,w.get('lv',2),answer=a,gk='mat15')
    for lg in LG: q[lg]={'q':MQ[lg],'opts':[MAT[x][['tr','fr','en'].index(lg)] for x in o],'exp':f"{MX[lg]}: {MAT[m][['tr','fr','en'].index(lg)]}. "+wexp(w,lg),'detail':detail(w,lg)}
    add(q,w)
# ---------- k-06: odd one out (text)
byg=collections.defaultdict(list)
for wid in ALL: byg[grp(EW[wid])].append(EW[wid])
for g,ws in byg.items():
    for _ in range(2):
        three=random.sample(ws,3); og=random.choice(NEAR[g]); others=[x for x in byg.get(og,[])] or [x for x in C['works'] if og in x['g']]
        odd=random.choice(others); o,a=opts4(odd,three)
        i=cnt['k-06']; cnt['k-06']+=1
        q={'type':'mcq','level':3,'year':odd['y'],'era':{'tr':'','fr':'','en':''},'region':odd['r'],'medium':'sculpture','tags':[g],'topics':sorted(set([g,og,'sculpture'])),
           'search':{'commons':'','wiki':{'en':''}},'id':f'k-06-{i}','t':T0+len(OUT),'noimg':1,'answer':a,'refs':[x['id'] for x in o]}
        for lg in LG:
            q[lg]={'q':{'tr':f"Hangisi \"{gname(g,'tr')}\" grubuna ait değil?",'fr':f"Laquelle n'appartient pas à « {gname(g,'fr')} » ?",'en':f"Which one does not belong to '{gname(g,'en')}'?"}[lg],
                   'opts':[wt(x,lg) for x in o],
                   'exp':{'tr':f"'{wt(odd,'tr')}' {gname(og,'tr')} örneğidir. Diğerleri {gname(g,'tr')}: "+', '.join(wt(t,'tr') for t in three)+'.',
                          'fr':f"« {wt(odd,'fr')} » relève de : {gname(og,'fr')}. Les autres : {gname(g,'fr')} — "+', '.join(wt(t,'fr') for t in three)+'.',
                          'en':f"'{wt(odd,'en')}' belongs to {gname(og,'en')}. The others are {gname(g,'en')}: "+', '.join(wt(t,'en') for t in three)+'.'}[lg],
                   'detail':[gdesc(g,lg)]}
        OUT.append(q)
# ---------- k-07: handwritten
def eraD(y): return {lg:clab(cent(y),lg) for lg in LG}
for h in HAND:
    i=cnt['k-07']; cnt['k-07']+=1
    q={'type':h['type'],'level':h['lv'],'year':h['y'],'era':eraD(h['y']),'region':h['r'],'medium':'sculpture','tags':[t for t in h['tp'] if not t.startswith('r-')],'topics':list(dict.fromkeys(h['tp'])),
       'search':{'commons':'','wiki':{'en':''}},'id':f'k-07-{i}','t':T0+len(OUT),'answer':h['ans'],'refs':h['refs']}
    w=EW.get(h['refs'][0]) if len(h['refs'])==1 else None
    if w:
        if w.get('img'): q['img']=w['img']
        q['ik']=w['src']; q['search']={'commons':w.get('wk',''),'wiki':{'en':w.get('wk','')}}
        if w.get('wk'): q['look']=w['wk']
    else: q['noimg']=1
    for lg in LG:
        t=h[lg]
        if h['type']=='mcq': q[lg]={'q':t[0],'opts':t[1],'exp':t[2],'detail':list(t[3:4])}
        elif h['type']=='tf': q[lg]={'q':t[0],'exp':t[1],'detail':[]}
        else: q[lg]={'q':t[0],'opts':t[1],'clues':t[2],'exp':t[3],'detail':[]}
    OUT.append(q)
    if w: w.setdefault('q',[]).append(q['id'])
print(dict(cnt),'total',len(OUT))
for q in OUT:
    if q['type'] in ('mcq','identify','clues'):
        for lg in LG: assert len(q[lg]['opts'])==4 and len(set(q[lg]['opts']))==4,(q['id'],lg,q[lg]['opts'])
for q in OUT:
    if q.get('refs'): C['refs'].setdefault(q['id'],q['refs'])
# write: all Parti 15 questions go to sorular-heykel.js
fn=f'{REPO}/data/sorular-heykel.js'; t=open('/home/claude/w/p15/orig/sorular-heykel.js',encoding='utf8').read(); old=json.loads(t[t.index('concat(')+7:t.rindex(')')])
old=[q for q in old if not q['id'].startswith('k-0')]+OUT
open(fn,'w',encoding='utf8').write('window.BANKP=(window.BANKP||[]).concat('+json.dumps(old,ensure_ascii=False,separators=(',',':'))+');\n')
print('heykel',len(OUT),'→',len(old))
open(kp,'w',encoding='utf8').write('window.CATALOG_DATA='+json.dumps(C,ensure_ascii=False,separators=(',',':'))+';\n')
