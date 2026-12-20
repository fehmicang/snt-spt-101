"""Parti 16 questions (q-01..q-07) -> data/sorular-tasarim.js; updates work q/src in data/katalog.js"""
import json,random,collections,sys
sys.path.insert(0,'/home/claude/w/p16')
random.seed(16)
from qhand16 import QS as HAND
from works16 import W as NEWW, RETAG
from groups16 import G as NG, NEAR, TY
REPO='/home/claude/snt-spt-101'
kp=REPO+'/data/katalog.js'
s=open(kp,encoding='utf8').read(); C=json.loads(s[s.index('=')+1:].rstrip().rstrip(';'))
EW={w['id']:w for w in C['works']}; EP={p['id']:p for p in C['people']}; G=C['groups']
D16=json.load(open('/home/claude/w/p16/data16.json',encoding='utf8')); NOTES=D16['notes']
LG=['tr','fr','en']
NEWIDS=['w:'+x[0] for x in NEWW]; ALL=NEWIDS+list(RETAG)
def gname(g,lg): return G[g]['n'][lg]
def gdesc(g,lg): return (G[g].get('s') or {}).get(lg,'')
def wt(w,lg): return w['t'][lg]
def cname(w,lg):
    if w.get('c'): return ' & '.join(EP[c]['n'][lg] for c in w['c'])
    return (w.get('cul') or {}).get(lg) or w.get('cu','')
def yy(w,lg): return ({'tr':'yaklaşık ','fr':'vers ','en':'c. '}[lg] if w.get('yp') else '')+str(w['y'])
def wexp(w,lg):
    t,n,y=wt(w,lg),cname(w,lg),yy(w,lg)
    return {'tr':f"Eser: '{t}' ({y}), {n}.",'fr':f"C'est « {t} » ({n}, {y}).",'en':f"This is '{t}' ({n}, {y})."}[lg]
def note(w,lg): return (NOTES.get(w['id']) or {}).get(lg,'')
def grp(w): return next((g for g in w['g'] if g in NG),None) or next((g for g in w['g'] if g in ('d-belle','d-sov','d-usgov','d-logo','d-info')),None)
RT={'europe':'r-europe','namerica':'r-namerica','americas':'r-namerica','asia':'r-fareast','africa':'r-africa','anatolia':'r-anatolia','middleeast':'r-islam','islam':'r-islam'}
def topics(w):
    t=list(w.get('tp') or w['g'])
    for x in ['design']+([RT[w['r']]] if w['r'] in RT else [])+[grp(w)]:
        if x and x not in t: t.append(x)
    return t
def roman(n):
    v=[(1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]; o=''
    for a,b in v:
        while n>=a: o+=b; n-=a
    return o
def cent(y): return (max(1,y)-1)//100+1
def clab(c,lg):
    if lg=='tr': return f'{c}. yüzyıl'
    if lg=='fr': return f'{roman(c)}e siècle'
    s='th' if 10<=c%100<=20 else {1:'st',2:'nd',3:'rd'}.get(c%10,'th'); return f'{c}{s} century'
def dlab(d,lg): return {'tr':f"{d}'ler" if d%100 not in (40,50,60,70) or True else '', 'fr':f'Années {d}','en':f'{d}s'}[lg]
def trsuf(d):
    # Turkish vowel harmony for decades: 1900'ler, 1910'lar, 1920'ler, 1930'lar, 1940'lar, 1950'ler, 1960'lar, 1970'ler, 1980'ler, 1990'lar
    last=d%100; m={0:"'ler",10:"'lar",20:"'ler",30:"'lar",40:"'lar",50:"'ler",60:"'lar",70:"'ler",80:"'ler",90:"'lar"}
    return f"{d}{m[last]}" if last else f"{d}'ler"
def dlab(d,lg): return {'tr':trsuf(d),'fr':f'Années {d}','en':f'{d}s'}[lg]
def era(y): return {lg:(dlab(y//10*10,lg) if y>=1400 else clab(cent(y),lg)) for lg in LG}
T0=1797950000000; cnt=collections.Counter(); OUT=[]
def base(pref,w,level,**k):
    i=cnt[pref]; cnt[pref]+=1
    q={'type':'identify','level':level,'year':w['y'],'era':era(w['y']),'region':w['r'],'medium':'design',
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
def nearok(g): return [x for x in NEAR[g] if x in G]
# ---------- q-01: which movement / period (image)
WHICHQ={'tr':'Bu tasarım hangi akıma, döneme ya da geleneğe ait?','fr':'À quel mouvement, période ou tradition appartient ce design ?','en':'Which movement, period or tradition does this design belong to?'}
for wid in ALL:
    w=EW[wid]; g=grp(w)
    if g not in NEAR: continue
    dist=random.sample(nearok(g),3); o,a=opts4(g,dist)
    q=base('q-01',w,w.get('lv',2),answer=a,gk='trad15')
    for lg in LG: q[lg]={'q':WHICHQ[lg],'opts':[gname(x,lg) for x in o],'exp':wexp(w,lg)+' '+gdesc(g,lg),'detail':detail(w,lg)}
    add(q,w)
# ---------- q-02: who made it
DES=[p['id'] for p in C['people'] if 'design' in (p.get('m') or []) and p['w']]
WHO={'tr':'Bu tasarımı kim yaptı?','fr':'Qui a conçu ce design ?','en':'Who designed this?'}
def who_dist(w):
    cre=set(w['c']); g=grp(w); fam=[g]+nearok(g)
    nm=lambda p:EP[p]['n']['en']
    same=[p for p in DES if p not in cre and g in EP[p]['g']]
    near=[p for p in DES if p not in cre and p not in same and any(x in EP[p]['g'] for x in fam)]
    pick=random.sample(same,min(2,len(same)))
    pool=[p for p in near if p not in pick]
    if len(pool)<3-len(pick): pool+=[p for p in sorted(DES,key=lambda p:abs((EP[p]['y'] or 0)-w['y'])) if p not in cre and p not in pick and p not in pool][:8]
    pick+=random.sample(pool,3-len(pick))
    names={nm(p) for p in pick}; assert len(names)==3
    return pick
for wid in NEWIDS:
    w=EW[wid]
    if not w.get('c') or len(w['c'])>1: continue
    dist=who_dist(w); o,a=opts4(w['c'][0],dist)
    q=base('q-02',w,min(6,w.get('lv',2)+1),who=1,answer=a)
    for lg in LG: q[lg]={'q':WHO[lg],'opts':[EP[x]['n'][lg] for x in o],'exp':wexp(w,lg),'detail':detail(w,lg)}
    add(q,w)
# ---------- q-03: true / false (group / decade-century / creator)
for i,wid in enumerate(NEWIDS):
    w=EW[wid]; g=grp(w); truth=random.random()<0.5
    k=['grp','time','cre'][i%3]
    if k=='time' and grp(w)=='d-olymp': k='grp'
    if k=='cre' and not w.get('c'): k='grp'
    q=base('q-03',w,w.get('lv',2),type='tf',pre=1,pk=k)
    if k=='grp':
        gg=g if truth else random.choice(nearok(g))
        st={lg:{'tr':f"Bu tasarım şuna aittir: {gname(gg,'tr')}.",'fr':f"Ce design relève de : {gname(gg,'fr')}.",'en':f"This design belongs to: {gname(gg,'en')}."}[lg] for lg in LG}
    elif k=='time':
        if w['y']>=1800:
            d=w['y']//10*10; dd=d if truth else random.choice([x for x in (d-20,d-10,d+10,d+20) if x<=2020])
            st={lg:{'tr':f"Bu tasarım {dlab(dd,'tr')}da yapıldı.",'fr':f"Ce design date des {dlab(dd,'fr').lower()}.",'en':f"This design was made in the {dlab(dd,'en')}."}[lg] for lg in LG}
            st['tr']=st['tr'].replace("'lerda","'lerde")
        else:
            c=cent(w['y']); cc=c if truth else random.choice([x for x in (c-2,c-1,c+1,c+2) if 0<x<=20])
            st={lg:{'tr':f"Bu eser {clab(cc,'tr')}da yapıldı.",'fr':f"Cette œuvre date du {clab(cc,'fr')}.",'en':f"This work was made in the {clab(cc,'en')}."}[lg] for lg in LG}
    else:
        p=w['c'][0] if truth else who_dist(w)[0]
        st={lg:{'tr':f"Bu tasarımı {EP[p]['n']['tr']} yaptı.",'fr':f"Ce design est de {EP[p]['n']['fr']}.",'en':f"This design is by {EP[p]['n']['en']}."}[lg] for lg in LG}
    q['answer']=truth
    for lg in LG:
        pre={'tr':'Doğru.' if truth else 'Yanlış.','fr':'Vrai.' if truth else 'Faux.','en':'True.' if truth else 'False.'}[lg]
        q[lg]={'q':st[lg],'exp':pre+' '+wexp(w,lg),'detail':detail(w,lg)}
    add(q,w)
# ---------- q-04: which decade (>=1800) / century (image)
DQ={'tr':'Bu tasarım hangi on yılda yapıldı?','fr':'De quelle décennie date ce design ?','en':'In which decade was this design made?'}
CQ={'tr':'Bu eser hangi yüzyılda yapıldı?','fr':'De quel siècle date cette œuvre ?','en':'In which century was this work made?'}
for wid in random.sample(NEWIDS,len(NEWIDS)):
    w=EW[wid]
    if cnt['q-04']>=110: break
    if grp(w)=='d-olymp': continue
    if w['y']>=1800:
        d=w['y']//10*10; cand=[x for x in (d-30,d-20,d-10,d+10,d+20,d+30) if x<=2020]; dist=random.sample(cand,3); o,a=opts4(d,dist)
        q=base('q-04',w,min(6,w.get('lv',2)+1),answer=a,gk='cent15')
        for lg in LG: q[lg]={'q':DQ[lg],'opts':[dlab(x,lg) for x in o],'exp':wexp(w,lg),'detail':detail(w,lg)}
    else:
        c=cent(w['y']); cand=[x for x in (c-3,c-2,c-1,c+1,c+2,c+3) if 0<x<=21]; dist=random.sample(cand,3); o,a=opts4(c,dist)
        q=base('q-04',w,min(6,w.get('lv',2)+1),answer=a,gk='cent15')
        for lg in LG: q[lg]={'q':CQ[lg],'opts':[clab(x,lg) for x in o],'exp':wexp(w,lg),'detail':detail(w,lg)}
    add(q,w)
# ---------- q-05: what kind of object (image) — confusable types excluded
TQ={'tr':'Bu ne tür bir tasarım?','fr':'De quel type de design s\'agit-il ?','en':'What kind of design is this?'}
TX={'tr':'Tür','fr':'Type','en':'Type'}
CONF={'manuscript':{'calligraphy','printed'},'printed':{'manuscript','magazine','calligraphy'},'calligraphy':{'manuscript','printed'},'magazine':{'printed','poster'},'poster':{'magazine','printed'},'object':{'vehicle'},'vehicle':{'object'},'chart':{'logo'},'logo':{'chart'}}
LI=LG.index
for wid in random.sample(NEWIDS,len(NEWIDS)):
    w=EW[wid]; t=w['ty']
    if cnt['q-05']>=80: break
    if t=='poster' and random.random()<0.6: continue
    ex={t}|CONF.get(t,set()); cand=[x for x in TY if x not in ex]
    dist=random.sample(cand,3); o,a=opts4(t,dist)
    q=base('q-05',w,max(1,w.get('lv',2)-1),answer=a,gk='mat15')
    for lg in LG: q[lg]={'q':TQ[lg],'opts':[TY[x][LI(lg)] for x in o],'exp':f"{TX[lg]}: {TY[t][LI(lg)]}. "+wexp(w,lg),'detail':detail(w,lg)}
    add(q,w)
# ---------- q-06: odd one out (text, titles only)
byg=collections.defaultdict(list)
for wid in ALL: byg[grp(EW[wid])].append(EW[wid])
for g,ws in byg.items():
    for _ in range(2):
        three=random.sample(ws,3); og=random.choice(nearok(g)); others=[x for x in C['works'] if og in x['g'] and x['m'] in ('design','print')]
        if not others: continue
        odd=random.choice(others); o,a=opts4(odd,three)
        if len({wt(x,'en') for x in o})<4: continue
        i=cnt['q-06']; cnt['q-06']+=1
        q={'type':'mcq','level':3,'year':odd['y'],'era':{'tr':'','fr':'','en':''},'region':odd['r'],'medium':'design','tags':[g],'topics':sorted(set([g,og,'design'])),
           'search':{'commons':'','wiki':{'en':''}},'id':f'q-06-{i}','t':T0+len(OUT),'noimg':1,'answer':a,'refs':[x['id'] for x in o]}
        for lg in LG:
            q[lg]={'q':{'tr':f"Hangisi \"{gname(g,'tr')}\" grubuna ait değil?",'fr':f"Lequel n'appartient pas à « {gname(g,'fr')} » ?",'en':f"Which one does not belong to '{gname(g,'en')}'?"}[lg],
                   'opts':[wt(x,lg) for x in o],
                   'exp':{'tr':f"'{wt(odd,'tr')}' şu gruba aittir: {gname(og,'tr')}. Diğerleri {gname(g,'tr')}: "+', '.join(wt(t,'tr') for t in three)+'.',
                          'fr':f"« {wt(odd,'fr')} » relève de : {gname(og,'fr')}. Les autres : {gname(g,'fr')} — "+', '.join(wt(t,'fr') for t in three)+'.',
                          'en':f"'{wt(odd,'en')}' belongs to {gname(og,'en')}. The others are {gname(g,'en')}: "+', '.join(wt(t,'en') for t in three)+'.'}[lg],
                   'detail':[gdesc(g,lg)]}
        OUT.append(q)
# ---------- q-07: handwritten
for h in HAND:
    i=cnt['q-07']; cnt['q-07']+=1
    tp=list(dict.fromkeys(h['tp']+([RT[h['r']]] if h['r'] in RT else [])))
    q={'type':h['type'],'level':h['lv'],'year':h['y'],'era':era(h['y']),'region':h['r'],'medium':'design','tags':[t for t in tp if not t.startswith('r-')],'topics':tp,
       'search':{'commons':'','wiki':{'en':''}},'id':f'q-07-{i}','t':T0+len(OUT),'answer':h['ans'],'refs':h['refs']}
    w=EW.get(h['refs'][0]) if len(h['refs'])==1 else None
    if w:
        if w.get('img'): q['img']=w['img']
        q['ik']=w['src']
        if w.get('wk'): q['look']=w['wk']; q['search']={'commons':w['wk'],'wiki':{'en':w['wk']}}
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
fn=f'{REPO}/data/sorular-tasarim.js'; t=open('/home/claude/w/p16/orig/sorular-tasarim.js',encoding='utf8').read(); old=json.loads(t[t.index('concat(')+7:t.rindex(')')])
old=[q for q in old if not q['id'].startswith('q-0')]+OUT
open(fn,'w',encoding='utf8').write('window.BANKP=(window.BANKP||[]).concat('+json.dumps(old,ensure_ascii=False,separators=(',',':'))+');\n')
print('tasarim',len(OUT),'→',len(old))
open(kp,'w',encoding='utf8').write('window.CATALOG_DATA='+json.dumps(C,ensure_ascii=False,separators=(',',':'))+';\n')
