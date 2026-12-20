"""Parti 14 questions: generated (c-01..c-05) + handwritten (c-06). Writes into data/sorular-*.js and updates work q/src in data/katalog.js"""
import json,random,collections,glob,sys,os
sys.path.insert(0,'/home/claude/w/p14')
random.seed(14)
from qhand14 import QS as HAND
REPO='/home/claude/snt-spt-101'
kp=REPO+'/data/katalog.js'
s=open(kp,encoding='utf8').read(); C=json.loads(s[s.index('=')+1:].rstrip().rstrip(';'))
EW={w['id']:w for w in C['works']}; EP={p['id']:p for p in C['people']}; G=C['groups']
from works14 import W as NEWW
NEWIDS=['w:'+x[0] for x in NEWW]
MOVS=['conceptual','minimalism','fluxus','perfart','landart','artepovera','nouveaurealisme','yba','feminist','chinacont','afrcont','installation','streetart','videoart','netart','gutai','monoha','relational','neoconcrete','trcont','popart','neoexpressionism','picturesgen','opart']
YR={'conceptual':(1965,1980),'minimalism':(1960,1975),'fluxus':(1959,1978),'perfart':(1960,2030),'landart':(1967,1985),'artepovera':(1967,1972),'nouveaurealisme':(1960,1970),'yba':(1988,2000),'feminist':(1970,2030),'chinacont':(1985,2030),'afrcont':(1980,2030),'installation':(1990,2030),'streetart':(1975,2030),'videoart':(1965,2030),'netart':(1965,2030),'gutai':(1954,1972),'monoha':(1968,1975),'relational':(1990,2005),'neoconcrete':(1959,1970),'trcont':(1975,2030),'popart':(1956,1970),'neoexpressionism':(1977,1990),'picturesgen':(1977,1990),'opart':(1955,1975)}
LG=['tr','fr','en']
def gname(g,lg): return G[g]['n'][lg]
def gdesc(g,lg): return (G[g].get('s') or {}).get(lg,'')
def era(y):
    d=y//10*10; return {'tr':f"{d}'ler" if str(d)[-2] not in '24' and not str(d).endswith('60') else f"{d}'lar",'fr':f'Années {d}','en':f'{d}s'}
def trdec(d):
    # Turkish suffix: 1960'lar, 1970'ler, 1980'ler, 1990'lar, 2000'ler, 2010'lar, 2020'ler, 1950'ler
    last={'0':{'19':'lar' if False else None}}
    m={'50':"'ler",'60':"'lar",'70':"'ler",'80':"'ler",'90':"'lar",'00':"'ler",'10':"'lar",'20':"'ler",'30':"'lar",'40':"'lar"}
    return f"{d}{m[str(d)[-2:]]}"
def eraD(y):
    d=y//10*10; return {'tr':trdec(d),'fr':f'Années {d}','en':f'{d}s'}
def wt(w,lg): return w['t'][lg]
def cname(w,lg):
    return ' & '.join(EP[c]['n'][lg] for c in w.get('c',[])) if w.get('c') else w.get('cu','')
def wexp(w,lg):
    t,n,y=wt(w,lg),cname(w,lg),w['y']
    return {'tr':f"Eser: '{t}' ({y}), {n}.",'fr':f"C'est « {t} » de {n} ({y}).",'en':f"This is '{t}' by {n} ({y})."}[lg]
def mov(w): return next((g for g in w['g'] if g in MOVS),None)
def topics(w): return list(w.get('tp') or ([g for g in w['g']]))
def regtag(r): return {'europe':'r-europe','namerica':'r-namerica','americas':'r-latam','asia':'r-fareast','africa':'r-africa','anatolia':'r-anatolia','islam':'r-islam','oceania':'r-other'}.get(r)
WHOQ={'sculpture':{'tr':'Bu heykeli kim yaptı?','fr':'Qui a réalisé cette sculpture ?','en':'Who made this sculpture?'},
      'performance':{'tr':'Bu performansı kim gerçekleştirdi?','fr':'Qui a réalisé cette performance ?','en':'Who made this performance?'},
      'photo':{'tr':'Bu fotoğrafı kim çekti?','fr':'Qui a pris cette photographie ?','en':'Who took this photograph?'},
      'painting':{'tr':'Bu eseri kim yaptı?','fr':'Qui a réalisé cette œuvre ?','en':'Who made this work?'}}
WHOD={'tr':'Bu işi kim yaptı?','fr':'Qui a réalisé cette œuvre ?','en':'Who made this work?'}
T0=1797800000000; cnt=collections.Counter(); OUT=[]
def base(pref,w,level,**k):
    i=cnt[pref]; cnt[pref]+=1
    q={'type':'identify','level':level,'year':w['y'],'era':eraD(w['y']),'region':w['r'],'medium':w['m'],'tags':[g for g in w['g']],'topics':topics(w),
       'search':{'commons':'','wiki':{'en':w.get('wk','')}},'id':f'{pref}-{i}','t':T0+len(OUT),'refs':[w['id']]}
    if w.get('wk'): q['look']=w['wk']; q['search']['commons']=w['wk']
    q.update(k); return q
def setimg(q,w,first):
    if first:
        if w.get('img'): q['img']=w['img']
    else: q['ik']=w['src']
def detail(w,lg):
    g=mov(w); return [gdesc(g,lg)] if g and gdesc(g,lg) else []
# ---------- pools
CW=[w for w in C['works'] if any(g in MOVS for g in w['g']) and (w.get('img') or w.get('wk')) and w['y']>=1950 and w.get('c')]
ART=[p for p in C['people'] if any(g in MOVS for g in p.get('g',[])) and p['role'] in ('artist','sculptor','photographer')]
print('pool works',len(CW),'artists',len(ART))
def who_dist(w):
    cre=set(w['c']); p0=EP[w['c'][0]]; fem=bool(p0.get('f'))
    cand=[p for p in ART if p['id'] not in cre]
    if fem:
        f=[p for p in cand if p.get('f')]
        if len(f)>=3: cand=f
    gw=set(w['g'])
    near=[p for p in cand if set(p['g'])&gw-{'postwar','contemporary'}]
    pool=near if len(near)>=3 else cand
    pick=random.sample(pool,min(len(pool),2))
    rest=[p for p in cand if p not in pick]; pick+=random.sample(rest,3-len(pick))
    return [p['id'] for p in pick]
def opts4(ans,dist):
    a=random.randrange(4); o=dist[:a]+[ans]+dist[a:]; return o,a
# ---------- c-01: who (new works)
for wid in NEWIDS:
    w=EW[wid]
    if not w.get('c'): continue
    dist=who_dist(w); ans=w['c'][0]; o,a=opts4(ans,dist)
    q=base('c-01',w,w['lv'],who=1,answer=a); setimg(q,w,True)
    st=WHOQ.get(w['m'],WHOD)
    for lg in LG: q[lg]={'q':st[lg] if w['m'] in WHOQ else WHOD[lg],'opts':[EP[x]['n'][lg] for x in o],'exp':wexp(w,lg),'detail':detail(w,lg)}
    OUT.append(q); w['src']=q['id']; w['q']=[q['id']]
# existing works whose src is fine: keep
# ---------- c-02: which movement
def mov_dist(w,g):
    y=w['y']; ex=set(w['g'])
    c=[m for m in MOVS if m not in ex and not (m=='perfart' and 'fluxus' in ex) ]
    near=[m for m in c if YR[m][0]-12<=y<=YR[m][1]+12]
    pool=near if len(near)>=3 else c
    return random.sample(pool,3)
for w in CW:
    g=mov(w)
    if not g: continue
    dist=mov_dist(w,g); o,a=opts4(g,dist)
    q=base('c-02',w,min(6,w['lv']+1),answer=a,gk='mov14'); setimg(q,w,False)
    for lg in LG: q[lg]={'q':{'tr':'Bu eser hangi akıma ya da sanat çevresine ait?','fr':'À quel mouvement ou à quelle scène artistique appartient cette œuvre ?','en':'Which movement or art scene does this work belong to?'}[lg],
        'opts':[gname(x,lg) for x in o],'exp':wexp(w,lg)+' '+gdesc(g,lg),'detail':[]}
    OUT.append(q); w.setdefault('q',[]).append(q['id'])
# ---------- c-03: true/false (creator / decade / movement)
kinds=['cre','dec','grp']
for i,w in enumerate([EW[x] for x in NEWIDS]+[w for w in CW if w['id'] not in NEWIDS][:5]):
    k=kinds[i%3]; truth=random.random()<0.5; g=mov(w)
    q=base('c-03',w,w['lv'],type='tf',pre=1,pk=k); setimg(q,w,False)
    if k=='cre':
        p=w['c'][0] if truth else who_dist(w)[0]
        st={lg:{'tr':f"Bu eseri {EP[p]['n']['tr']} yaptı.",'fr':f"Cette œuvre est de {EP[p]['n']['fr']}.",'en':f"This work is by {EP[p]['n']['en']}."}[lg] for lg in LG}
    elif k=='dec':
        d=w['y']//10*10; dd=d if truth else random.choice([x for x in (d-20,d-10,d+10,d+20) if x<=2020])
        e=eraD(dd); loc=e['tr']+('de' if e['tr'].endswith('ler') else 'da'); st={lg:{'tr':f"Bu eser {loc} yapıldı.",'fr':f"Cette œuvre date des {e['fr'].lower()}.",'en':f"This work was made in the {e['en']}."}[lg] for lg in LG}
    else:
        gg=g if truth else mov_dist(w,g)[0]
        st={lg:{'tr':f"Bu eser şu akıma ya da sanat çevresine aittir: {gname(gg,'tr')}.",'fr':f"Cette œuvre relève de : {gname(gg,'fr')}.",'en':f"This work belongs to: {gname(gg,'en')}."}[lg] for lg in LG}
    q['answer']=truth
    for lg in LG:
        pre={'tr':'Doğru.' if truth else 'Yanlış.','fr':'Vrai.' if truth else 'Faux.','en':'True.' if truth else 'False.'}[lg]
        q[lg]={'q':st[lg],'exp':pre+' '+wexp(w,lg),'detail':detail(w,lg)}
    OUT.append(q); w.setdefault('q',[]).append(q['id'])
# ---------- c-04: decade
dec_pool=[EW[x] for x in NEWIDS]
random.shuffle(dec_pool)
for w in dec_pool[:62]:
    d=w['y']//10*10; cand=[x for x in (d-30,d-20,d-10,d+10,d+20) if 1950<=x<=2020]
    dist=random.sample(cand,3); o,a=opts4(d,dist)
    q=base('c-04',w,min(6,w['lv']+1),answer=a,gk='when14'); setimg(q,w,False)
    for lg in LG: q[lg]={'q':{'tr':'Bu eser hangi on yılda yapıldı?','fr':'De quelle décennie date cette œuvre ?','en':'In which decade was this work made?'}[lg],'opts':[eraD(x)[lg] for x in o],'exp':wexp(w,lg),'detail':detail(w,lg)}
    OUT.append(q); w.setdefault('q',[]).append(q['id'])
# ---------- c-05: odd one out (text)
byg=collections.defaultdict(list)
for w in CW:
    g=mov(w)
    if g: byg[g].append(w)
for g,ws in byg.items():
    if len(ws)<3: continue
    n=min(4,max(1,len(ws)//3))
    for _ in range(n):
        three=random.sample(ws,3)
        others=[x for x in CW if g not in x['g'] and mov(x) and x['id'] not in [t['id'] for t in three]]
        odd=random.choice(others); o,a=opts4(odd,three)
        i=cnt['c-05']; cnt['c-05']+=1
        q={'type':'mcq','level':3,'year':odd['y'],'era':{'tr':'','fr':'','en':''},'region':odd['r'],'medium':odd['m'],'tags':[g],'topics':sorted(set([g,mov(odd)]+[t for t in odd.get('tp',[]) if t in ('sculpture','painting','newmedia','performance','photo')])),
           'search':{'commons':'','wiki':{'en':''}},'id':f'c-05-{i}','t':T0+len(OUT),'noimg':1,'answer':a,'refs':[x['id'] for x in o]}
        for lg in LG:
            q[lg]={'q':{'tr':f"Hangisi \"{gname(g,'tr')}\" grubuna ait değil?",'fr':f"Lequel n'appartient pas à « {gname(g,'fr')} » ?",'en':f"Which one does not belong to '{gname(g,'en')}'?"}[lg],
                   'opts':[f"{wt(x,lg)} ({cname(x,lg)})" for x in o],
                   'exp':{'tr':f"'{wt(odd,'tr')}' ({cname(odd,'tr')}) {gname(mov(odd),'tr')} örneğidir. Diğerleri {gname(g,'tr')}: "+', '.join(f"{wt(t,'tr')} ({cname(t,'tr')})" for t in three)+'.',
                          'fr':f"« {wt(odd,'fr')} » ({cname(odd,'fr')}) relève de : {gname(mov(odd),'fr')}. Les autres : {gname(g,'fr')} — "+', '.join(f"{wt(t,'fr')} ({cname(t,'fr')})" for t in three)+'.',
                          'en':f"'{wt(odd,'en')}' ({cname(odd,'en')}) belongs to {gname(mov(odd),'en')}. The others are {gname(g,'en')}: "+', '.join(f"{wt(t,'en')} ({cname(t,'en')})" for t in three)+'.'}[lg],
                   'detail':[gdesc(g,lg)] if gdesc(g,lg) else []}
        OUT.append(q)
# ---------- c-06: handwritten
for h in HAND:
    i=cnt['c-06']; cnt['c-06']+=1
    rt=regtag(h['r']); tp=list(dict.fromkeys(h['tp']+([rt] if rt else [])+(['postwar' if h['y']<1980 else 'contemporary'] if h['y']>=1945 else [])))
    q={'type':h['type'],'level':h['lv'],'year':h['y'],'era':eraD(h['y']),'region':h['r'],'medium':h['m'],'tags':[t for t in tp if not t.startswith('r-')],'topics':tp,
       'search':{'commons':'','wiki':{'en':''}},'id':f'c-06-{i}','t':T0+len(OUT),'answer':h['ans'],'refs':h['refs']}
    w=EW.get(h['refs'][0]) if len(h['refs'])==1 else None
    if w:
        q['ik']=w['src']; q['search']={'commons':w.get('wk',''),'wiki':{'en':w.get('wk','')}}
        if w.get('wk'): q['look']=w['wk']
    elif h.get('look'):
        q['look']=h['look']; q['search']={'commons':h['look'],'wiki':{'en':h['look']}}
    else: q['noimg']=1
    if h.get('yt'): q['yt']=h['yt']
    for lg in LG:
        t=h[lg]
        if h['type']=='mcq': q[lg]={'q':t[0],'opts':t[1],'exp':t[2],'detail':list(t[3:4])}
        elif h['type']=='tf': q[lg]={'q':t[0],'exp':t[1],'detail':[]}
        else: q[lg]={'q':t[0],'opts':t[1],'clues':t[2],'exp':t[3],'detail':[]}
    OUT.append(q)
    if w: w.setdefault('q',[]).append(q['id'])
print(dict(cnt), 'total',len(OUT))
# sanity
for q in OUT:
    if q['type'] in ('mcq','identify','clues'):
        for lg in LG: assert len(q[lg]['opts'])==4 and len(set(q[lg]['opts']))==4,(q['id'],q[lg]['opts'])
# refs index
for q in OUT:
    for r in q.get('refs',[]): C['refs'].setdefault(q['id'],q['refs'])
# ---------- write into the per-field files
keys=['architecture','sculpture','painting','design','music','literature','performance','cinema','animation','photo','tvradio','newmedia','comics','videogames']
TR={'architecture':'mimari','sculpture':'heykel','painting':'resim','design':'tasarim','music':'muzik','literature':'edebiyat','performance':'sahne','cinema':'sinema','animation':'animasyon','photo':'fotograf','tvradio':'radyotv','newmedia':'yenimedya','comics':'cizgiroman','videogames':'oyun','genel':'genel'}
parts=collections.defaultdict(list)
for q in OUT:
    k=next((k for k in keys if k in (q.get('topics') or [])),'genel'); parts[TR[k]].append(q)
for n,arr in parts.items():
    fn=f'{REPO}/data/sorular-{n}.js'; src=f'/home/claude/w/p14/orig/sorular-{n}.js'
    if os.path.exists(src): t=open(src,encoding='utf8').read(); old=json.loads(t[t.index('concat(')+7:t.rindex(')')])
    else: old=[]
    old=[q for q in old if not q['id'].startswith('c-0')]+arr
    open(fn,'w',encoding='utf8').write('window.BANKP=(window.BANKP||[]).concat('+json.dumps(old,ensure_ascii=False,separators=(',',':'))+');\n')
    print(n,len(arr),'→',len(old))
open(kp,'w',encoding='utf8').write('window.CATALOG_DATA='+json.dumps(C,ensure_ascii=False,separators=(',',':'))+';\n')
json.dump(sorted(parts),open('/home/claude/w/p14/parts.json','w'))
