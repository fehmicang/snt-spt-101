"""Parti 30 (v42): 175 television, video and radio works, 15 clusters, questions tv-01..tv-09. Run AFTER p29/build29.py (reads its data/katalog.js).
Images are only linked (kaynak30.txt -> gorsel30.json), never copied. Writes data/katalog.js, data/sorular-tv.js, data/tvradyo30.js."""
import json,os,re,sys,random,unicodedata
from collections import Counter
D=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.abspath(D+'/../..'); sys.path.insert(0,D)
from groups30 import G as NG,NEAR,CT,REGG,PLACE,T
OLDP=[]
LG=('tr','fr','en'); rd=lambda f:open(f'{D}/{f}',encoding='utf8').read()
s=open(REPO+'/data/katalog.js',encoding='utf8').read(); C=json.loads(s[s.index('=')+1:].rstrip().rstrip(';')); G=C['groups']; EW={w['id']:w for w in C['works']}; EP={p['id']:p for p in C['people']}
assert 'tvart' not in G and 'vgearly' in G,'run build28.py and build29.py first'
slug=lambda n:re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',n.replace('ı','i').replace('ø','o').replace('ł','l').replace('Ł','L')).encode('ascii','ignore').decode().lower()).strip('-')
join=lambda n,lg:n.replace(' & ',{'tr':' ve ','fr':' et ','en':' and '}[lg]) if n.count(' & ')<2 else ', '.join(n.split(' & ')[:-1])+{'tr':' ve ','fr':' et ','en':' and '}[lg]+n.split(' & ')[-1]
REG={'asia':'jp cn tw kr','americas':'br ar cl co mx','namerica':'us ca','africa':'za et zw cd','middleeast':'ir lb eg','anatolia':'tr'}; REG={c:r for r,l in REG.items() for c in l.split()}
RT={'europe':'r-europe','namerica':'r-namerica','asia':'r-fareast','southasia':'r-southasia','americas':'r-latam','africa':'r-africa','oceania':'r-other','middleeast':'r-islam','anatolia':'r-anatolia'}
WOMEN=['VALIE EXPORT','Nancy Holt','Joan Jonas','Lynda Benglis','Steina','Shigeko Kubota','Marie-Jo Lafontaine','Dara Birnbaum','Mako Idemitsu','Susan Mogul','Hermine Freed','Ulrike Rosenbach','Roussopoulos','Suzanne Lacy','Martha Rosler','Sanja Iveković','Howardena Pindell','Mona Hatoum','Eija-Liisa Ahtila','Pipilotti Rist','Ingeborg Bachmann','Anne-Marie Miéville','Fujiko Nakaya','Mariko Mori','Kimsooja','Cao Fei','Marta Minujín','Anna Bella Geiger','Letícia Parente','Sonia Andrade','Pola Weiss','Sandra Kogut','Ximena Cuevas','Nil Yalter','Shirin Neshat','İnci Eviner','Minnette Vári','Berni Searle','Penny Siopis']
# pictures that show the title (never "which work is this?"), and portraits of radio authors (w.pt: the work has no picture)
TI=set('land-art-tv reverse-television maso-et-miso scum-manifesto-1967 lord-of-the-universe ways-of-seeing quad pop-goes-the-easel the-third-memory whose-utopia lingchi-echoes minamata-video-diary'.split())
PT={'comedy-of-danger':'Richard Hughes','lindberghflug':'Bertolt Brecht','fall-of-the-city':'Archibald MacLeish','war-of-the-worlds-radio':'Orson Welles','jugement-de-dieu':'Antonin Artaud','traume-eich':'Günter Eich','under-milk-wood':'Dylan Thomas & Caitlin Macnamara','all-that-fall':'Samuel Beckett','gute-gott-manhattan':'Ingeborg Bachmann','die-maschine':'Georges Perec','hitchhikers-guide':'Douglas Adams','embers':None}
# works already in the catalogue that also belong to a new cluster (shown there, not asked again)
OLD={'tvsculp':['w:tv-buddha','w:tv-cello'],'tvfem':['w:semiotics-kitchen'],'tvproj':['w:ever-is-over-all']}
GOR=json.loads(rd('gorsel30.json')); rows=[]; grp=None
for f in ('w1.txt','w2.txt','w3.txt'):
    for l in rd(f).strip().split('\n'):
        if not l: continue
        if l[0]=='@': grp=l[1:]; continue
        a=l.split('|'); assert len(a)==10,l; rows.append((grp,a))
assert len(rows)==175 and len({a[0] for _,a in rows})==175
games={}; main={}; NOTE={}; TK={}; VW={}; CAPT={}; new=[]; byname={p['n']['en']:p for p in C['people']}; noimg=[]; SL={}
for g,(o,n,se) in NG.items():
    N=dict(zip(LG,n)); ys=[int(a[2]) for gg,a in rows if gg==g]; G[g]={'k':'smov','o':o,'y':[min(ys),max(ys)],'yr':re.search(r'\((.+)\)',n[2]).group(1),'art':'tvradio','n':N,'s':{lg:N[lg]+(' : ' if lg=='fr' else ': ')+t for lg,t in zip(LG,se)}}; games[g]=[]
    assert G[g]['yr']==f'{min(ys)}–{max(ys)}',(g,min(ys),max(ys))
for grp,a in rows:
    sl,ti,y,who,ct,lv,tk,*nn=a; y=int(y); wid='w:'+sl; assert wid not in EW,wid; assert ct in CT,ct; assert tk in T,tk
    tt=(ti.split('~')+[ti.split('~')[0]]*3)[:3]; per='modern' if y<1945 and 'modern' in G else 'postwar' if y<1980 else 'contemporary'; r=REG.get(ct,'europe')
    w={'id':wid,'t':{'en':tt[0],'tr':tt[1],'fr':tt[2] if '~' in ti and ti.count('~')>1 else tt[0]},'y':y,'yp':1,'m':'tvradio','r':r,'g':[per,grp],'lv':int(lv),'q':[],'pl':{},'src':'H:tv-'+sl,'ct':ct,'tp':['tvradio',per,RT[r],grp]}
    kind,nmx=who[0],who[2:]; kind='S' if nmx.count(' & ')>2 else kind
    if any(z in nmx for z in WOMEN): w['women']=1; w['tp'].append('women')
    if kind=='P':
        en=join(nmx,'en'); p=byname.get(en)
        if not p:
            pid='p:'+slug(nmx); assert pid not in EP,pid; p={'id':pid,'n':{lg:join(nmx,lg) for lg in LG},'w':[],'g':[],'m':['tvradio'],'by':None,'y':y,'role':'artist'}; C['people'].append(p); EP[pid]=p; byname[en]=p
            if 'women' in w and ' & ' not in nmx: p['f']=1
        else: OLDP.append(en)
        if 'tvradio' not in p['m']: p['m'].append('tvradio')
        w['c']=[p['id']]; p['w'].append(wid)
        for gg in (per,grp):
            if gg not in p['g']: p['g'].append(gg)
    else: w['cul']={lg:join(nmx,lg) for lg in LG}
    im=GOR.get(sl) or []
    if im:
        im=[[x[0],x[1],x[2] or ('© '+join(nmx,'en') if 'rights' in x[3] else ''),x[3],x[4]] for x in im]; x=im[0]
        w['img']={'src':x[0],'link':x[1],'credit':x[2],'lic':x[3],'from':x[4]}
        if im[1:]: VW[wid]=im[1:]
    else: noimg.append(sl)
    if sl in TI: w['ti']=1
    if sl in PT: w['pt']=1
    C['works'].append(w); EW[wid]=w; new.append(wid); SL[wid]=sl; games[grp].append(wid); main[wid]=grp; NOTE[wid]=dict(zip(LG,nn)); TK[wid]=tk
    if sl in PT:
        p=PT[sl]; CAPT[wid]={lg:NOTE[wid][lg]+(({'tr':f' (Görselde: {join(p,lg)})','fr':f" (Sur l'image : {join(p,lg)})",'en':f' (In the picture: {join(p,lg)})'} if p else {'tr':' (Görselde: el yazması)','fr':" (Sur l'image : le manuscrit)",'en':' (In the picture: the manuscript)'})[lg]) for lg in LG}
W=lambda sl:bysl0[sl]
bysl0={v:k for k,v in SL.items()}
for g,L in OLD.items():
    for x in L:
        for k in ('g','tp'): EW[x][k].append(g)
        if EW[x].get('c'):
            p=EP[EW[x]['c'][0]]
            if g not in p['g']: p['g'].append(g)
print('gorselsiz:',len(noimg),noimg); print('eski kisiler:',sorted(set(OLDP))); assert not [k for k in GOR if k not in bysl0]
assert all('w:'+k in EW for k in TI|set(PT))
# ---------------- clusters
CLS=[]
for f in ('c1.txt','c2.txt'):
    for blk in rd(f).split('\n@'):
        L=blk.strip().lstrip('@').split('\n'); cid,g,yr,rep,reg,core=L[0].split('|'); X={}
        for l in L[1:]:
            k,v=l.split(': ',1)
            if '.' in k: a,lg=k.split('.'); X.setdefault(a,{})[lg]=v
            else: X[k]=W(v)
        c={'id':cid,'g':g,'yr':yr,'rep':W(rep),'region':reg,'core':[W(x) for x in core.split(',')],'i':X['i'],'d':[X['d']],'sum':X['s'],'cs':[{'h':X['h1'],'t':X['t1'],'w':X['w1']},{'h':X['h2'],'t':X['t2'],'w':X['w2']}],'kind':'trad','br':'tvradio','a':[],'sig':{},'n':G[g]['n']}
        for x in c['core']+[c['rep'],X['w1'],X['w2']]: assert x in games[g],(cid,x); assert EW[x].get('img'),x
        assert yr==G[g]['yr'],(cid,yr,G[g]['yr'])
        rest=sorted([EW[x] for x in games[g]+OLD.get(g,[]) if x not in c['core'] and (EW[x].get('img') or x in OLD.get(g,[]))],key=lambda w:(w['lv'],w['y'])); k=max(3,round(len(rest)*.5)); c['w2']=[w['id'] for w in rest[:k]]; c['w3']=[w['id'] for w in rest[k:]]; CLS.append(c)
assert {c['g'] for c in CLS}==set(NG)
TH={c['id']:EW[c['rep']]['img']['src'].replace('/w780/','/w500/').replace('/1280px-','/500px-') for c in CLS}
# ---------------- which groups would ALSO be a fair answer for a game (never used as distractors)
ALSO={k:v.split() for k,v in {'black-gate-cologne':'tvsynth tvfirst','identifications':'tvfirst','land-art-tv':'tvlesson','medium-is-the-medium':'tvsynth tvfirst','tv-as-a-fireplace':'tvfirst','self-burial':'tvfirst','facing-a-family':'tvfirst tvfem','tv-interruptions':'tvfirst','burden-commercials':'tvguer tvfirst','this-is-a-television-receiver':'tvsynth tvfirst','good-morning-mr-orwell':'tvsynth','monodramas':'tvauthor','sun-in-your-head':'tvsynth','outer-and-inner-space':'tvsculp','live-taped-video-corridor':'tvsculp tvproj','vertical-roll':'tvfem tvsynth','now-benglis':'tvfem tvsynth','three-transitions':'tvsynth','boomerang-holt':'tvart tvfem','present-continuous-pasts':'tvsculp','beatles-electroniques':'tvfirst','einstine':'tvfirst','illuminated-music':'tvart tvfirst','scape-mates':'tvfirst','global-groove':'tvart tvfirst','mona-lisa-matsumoto':'tvfirst','violin-power':'tvfirst tvfem','noisefields':'tvfirst','exposition-of-music':'tvfirst tvsynth','wipe-cycle':'tvfirst','tv-garden':'tvfirst','duchampiana-nude':'tvfem tvfirst','park-stone-tower':'tvfirst','inasmuch':'tvproj','the-watching':'tvproj','what-a-woman-made':'tvfirst','take-off':'tvfirst','art-herstory':'tvlesson tvfirst tvsynth','rosenbach-amazon':'tvfirst','maso-et-miso':'tvguer','scum-manifesto-1967':'tvguer','ya-qua-pas-baiser':'tvfem','lord-of-the-universe':'tvart','media-burn':'tvart tvfirst','the-eternal-frame':'tvart tvfirst','herb-schiller-reads':'tvart','born-to-be-sold':'tvfem','tongues-untied':'tvauthor','gulf-crisis-tv':'tvart','handsworth-songs':'tvauthor','measures-of-distance':'tvguer','free-white-and-21':'tvguer','make-up-make-down':'tvfirst','wonder-woman-birnbaum':'tvart tvguer','learn-where-meat':'tvfirst','vital-statistics':'tvfirst','pour-your-body-out':'tvfem','the-house-ahtila':'tvfem tvauthor','nantes-triptych':'tvsculp','six-fois-deux':'tvart tvguer tvlesson','quad':'tvart','culloden':'tvguer','elgar':'tvauthor','pop-goes-the-easel':'tvauthor tvart','ways-of-seeing':'tvauthor tvguer tvfem','state-of-the-art':'tvart'}.items()}
bysl={SL[x]:x for x in new}
for k in ALSO: assert k in bysl,k
def also(x): return set(ALSO.get(SL[x],()))
TOP=[g for g in NG if g not in REGG]; RG=[g for g in NG if g in REGG]
# ---------------- questions
R=random.Random(3030); T0=1799950000000; OUT=[]; E0={'tr':'','fr':'','en':''}
nm=lambda g,lg:G[g]['n'][lg]; gs=lambda g,lg:G[g]['s'][lg]; ttl=lambda w,lg:w['t'][lg]
def whon(w,lg): return EP[w['c'][0]]['n'][lg] if w.get('c') else w['cul'][lg]
def exp(w,lg): t,d,y=ttl(w,lg),whon(w,lg),w['y']; return ({'tr':f"Eser: '{t}' ({y}), {d}. ",'fr':f"C'est « {t} », de {d} ({y}). ",'en':f"This is '{t}' by {d} ({y}). "}[lg]+NOTE[w['id']][lg]).strip()
def add(pre,q,w=None,g=None,pic=True):
    n=sum(1 for x in OUT if x['id'].startswith(pre+'-')); q={'type':q.pop('type'),'level':q.pop('level',3),**q}; q.setdefault('era',E0); q['region']='world'; q['medium']='tvradio'; tp=(w or {}).get('tp',[])
    q['tags']=list(w['g']) if w else [g]; q['topics']=list(dict.fromkeys(['tvradio']+list(tp)+([g] if g else []))); q['search']={'commons':'','wiki':{'en':''}}; q['id']=f'{pre}-{n}'; q['t']=T0+len(OUT)
    if w:
        q['refs']=[w['id']]; q['year']=w['y']
        if pic and w.get('img') and not w.get('pt'): q['img']=w['img']; q['ik']=w['src']
        else: q['noimg']=1
        w['q'].append(q['id'])
    for lg in LG: q[lg].setdefault('detail',[])
    OUT.append(q); return q
def opts(corr,dist,lab):
    o=[corr]+dist; assert len(dist)==3; R.shuffle(o); L={lg:[lab(x,lg) for x in o] for lg in LG}
    for lg in LG: assert len(set(L[lg]))==4,L[lg]
    return o.index(corr),L
LV=lambda w:min(6,w['lv']+1)
show=lambda w:bool(w.get('img')) and not w.get('pt')
Q={'01':(('Bu iş hangi gruba ait?','À quel groupe appartient cette œuvre ?','Which group does this work belong to?'),('“%s” hangi gruba ait?','À quel groupe appartient « %s » ?','Which group does “%s” belong to?')),
'07':(('Bu iş kimin?','De qui est cette œuvre ?','Whose work is this?'),('“%s” kimin işi?','De qui est « %s » ?','Who made “%s”?')),
'08':(('Bu işi yapan sanatçı hangi ülkeyle anılır?','À quel pays associe-t-on l\'artiste de cette œuvre ?','Which country is the artist of this work associated with?'),('“%s” adlı işi yapan sanatçı hangi ülkeyle anılır?','À quel pays associe-t-on l\'artiste de « %s » ?','Which country is the artist of “%s” associated with?'))}
def stemq(k,w,lg): i=LG.index(lg); return Q[k][0][i] if show(w) else Q[k][1][i]%ttl(w,lg)
parts=lambda p:set(re.split(r', | and ',EP[p]['n']['en']))
# 01 which field
for g in NG:
    for x in games[g]:
        if main[x]!=g: continue
        w=EW[x]; no=also(x)|{g}; pool=[h for h in (RG if g in RG else TOP) if h not in no]; near=[h for h in NEAR[g] if h in pool]; R.shuffle(near); far=[h for h in pool if h not in near]; d=(near[:2]+R.sample(far,min(len(far),3))+near[2:])[:3]; a,o=opts(g,d,nm)
        add('tv-01',{'type':'identify','level':LV(w),'mov':1,'answer':a,**{lg:{'q':stemq('01',w,lg),'opts':o[lg],'exp':exp(w,lg),'detail':[gs(g,lg)]} for lg in LG}},w,g)
# 02 from the description to the game
STOP=set('the a an of in and le la les un une des du de et bir ve ile sur pour with without that this cette est not game games'.split())
LEAK=set()
def leaks(w,lg):
    n=NOTE[w['id']][lg].lower(); return any(z[:5] in n for z in re.findall(r"\w+",ttl(w,'en').lower()) if len(z)>3 and z not in STOP)
def clean(w,lg):
    sur=[z.split()[-1].lower() for z in re.split(', | and | ve | et ',whon(w,lg))]+[z.lower() for z in whon(w,lg).split() if len(z)>5]; ss=re.findall(r'.+?[.!?»"](?=\s|$)|.+$',NOTE[w['id']][lg]); return ' '.join(s.strip() for s in ss if not any(z in s.lower() for z in sur)).strip()
skip=[]
for g in NG:
    for x in games[g]:
        if main[x]!=g: continue
        w=EW[x]; cl={lg:clean(w,lg) for lg in LG}
        if SL[x] in LEAK or any(leaks(w,lg) for lg in LG) or min(map(len,cl.values()))<55: skip.append(x[2:]); continue
        pool=sorted([EW[z] for z in games[g] if z!=x],key=lambda z:abs(z['y']-w['y'])+R.random()*8)[:6]; a,o=opts(w,R.sample(pool,3),ttl)
        add('tv-02',{'type':'mcq','level':LV(w),'answer':a,**{lg:{'q':{'tr':'Bu hangi iş? “%s”','fr':'Quelle est cette œuvre ? « %s »','en':'Which work is this? “%s”'}[lg]%cl[lg],'opts':o[lg],'exp':exp(w,lg),'detail':[gs(g,lg)]} for lg in LG}},w,g,pic=not w.get('ti'))
print('02 atlanan',len(skip),skip)
# 03 odd one out
used=set()
for g in NG:
    for k in range(2):
        th=R.sample(games[g],3); cand=[(h,z) for h in NEAR[g] for z in games[h] if main[z]==h and g not in also(z) and z not in used and not (g in RG and h in RG and False)]; h,odd=R.choice(cand); used.add(odd); a,o=opts(odd,th,lambda z,lg:ttl(EW[z],lg))
        q=add('tv-03',{'type':'mcq','level':3+k,'noimg':1,'answer':a,**{lg:{'q':{'tr':f'Hangisi bu gruba ait değil: {nm(g,lg)}?','fr':f"Quelle œuvre n'appartient pas à ce groupe : {nm(g,lg)} ?",'en':f'Which work does not belong to this group: {nm(g,lg)}?'}[lg],'opts':o[lg],'exp':f"{ttl(EW[odd],lg)} ({whon(EW[odd],lg)}, {EW[odd]['y']}): {nm(h,lg)}. "+'; '.join(f"{ttl(EW[z],lg)} ({whon(EW[z],lg)}, {EW[z]['y']})" for z in th)+f': {nm(g,lg)}.','detail':[gs(g,lg)]} for lg in LG}},None,g); q['refs']=th+[odd]
# 04 match: game -> maker (people only), or game -> country in the regional groups
ctn=lambda c,lg:CT[c][LG.index(lg)]
for g in NG:
    if g in PLACE: who=lambda x,lg:ctn(EW[x]['ct'],lg); stem=('İşleri sanatçılarının ülkesiyle eşleştir.','Associe chaque œuvre au pays de son artiste.','Match each work with its artist\'s country.'); pool=list(games[g])
    else: who=lambda x,lg:whon(EW[x],lg); stem=('İşleri yapanlarıyla eşleştir.','Associe chaque œuvre à son auteur.','Match each work with its maker.'); pool=[x for x in games[g] if EW[x].get('c') and EW[x]['lv']<=4]
    us=set()
    for k in range(2):
        R.shuffle(pool); sel=[]; ds=set()
        for x in pool:
            d=set(re.split(', | and ',who(x,'en')))
            if x in us or d&ds: continue
            sel.append(x); ds|=d
            if len(sel)==4: break
        if len(sel)<4: break
        us|=set(sel); ws=[EW[x] for x in sel]; stm=dict(zip(LG,stem))
        q=add('tv-04',{'type':'match','level':3+k,'noimg':1,**{lg:{'q':stm[lg],'left':[f"{ttl(w,lg)} ({w['y']})" for w in ws],'right':[who(w['id'],lg) for w in ws],'notes':[NOTE[w['id']][lg] for w in ws],'exp':f'{nm(g,lg)}. '+'; '.join(f"{ttl(w,lg)} = {who(w['id'],lg)}" for w in ws)+'.'} for lg in LG}},None,g); q['refs']=sel
# 05 order
for g in NG:
    ys={}
    for x in sorted(games[g],key=lambda x:EW[x]['lv']): ys.setdefault(EW[x]['y'],x)
    yy=sorted(ys)
    if len(yy)<4: print('05 yok',g); continue
    best=max((sorted(R.sample(yy,4)) for _ in range(40)),key=lambda s:min(b-a for a,b in zip(s,s[1:]))); ws=[EW[ys[y]] for y in best]
    q=add('tv-05',{'type':'order','level':4,'noimg':1,'years':[str(y) for y in best],**{lg:{'q':{'tr':'Bu işleri eskiden yeniye sırala.','fr':'Classe ces œuvres de la plus ancienne à la plus récente.','en':'Put these works in order, oldest first.'}[lg],'items':[ttl(w,lg) for w in ws],'exp':' → '.join(f"{ttl(w,lg)} ({w['y']})" for w in ws)+f'. {nm(g,lg)}.'} for lg in LG}},None,g); q['refs']=[w['id'] for w in ws]
# 06 hand-written
S3=lambda t:[x.strip() for x in t.split('||')]
for blk in rd('qhand30.txt').strip().split('\n#'):
    L=blk.strip().lstrip('#').split('\n'); h=L[0].split(); ty,lv,g=h[0],int(h[1]),h[2]; f={k:[S3(l[2:]) for l in L[1:] if l.startswith(k+':')] for k in 'qoec'}; q={'type':ty,'level':lv,'noimg':1}
    if ty=='clues':
        a,o=opts(g,R.sample(NEAR[g],3),nm); q['answer']=a; q['mov']=1; c=[c for c in CLS if c['g']==g][0]
        for i,lg in enumerate(LG): q[lg]={'q':{'tr':'Ben hangi grubum?','fr':'Quel groupe suis-je ?','en':'Which group am I?'}[lg],'clues':[x[i] for x in f['c']],'opts':o[lg],'exp':{'tr':'Cevap: ','fr':'Réponse : ','en':'Answer: '}[lg]+nm(g,lg)+'. '+c['sum'][lg],'detail':[gs(g,lg)]}
    else:
        O=f['o'][0]; O=O*3 if len(O)==1 else O; oo=[[y.strip() for y in x.split(' ; ')] for x in O]; ix=[0,1,2,3]; R.shuffle(ix); q['answer']=ix.index(0)
        for i,lg in enumerate(LG): q[lg]={'q':f['q'][0][i],'opts':[oo[i][j] for j in ix],'exp':f['e'][0][i],'detail':[gs(g,lg)]}
    add('tv-06',q,None,g)
# 07 who made it? only people, levels 1-4
for g in NG:
    dirs=lambda h:{EW[x]['c'][0] for x in games[h] if EW[x].get('c')}
    for x in games[g]:
        w=EW[x]
        if main[x]!=g or not w.get('c') or w['lv']>4: continue
        me=w['c'][0]; pool=[p for p in sorted(dirs(g)-{me}) if not parts(p)&parts(me)]
        if len(pool)<3: pool+=[p for h in NEAR[g] for p in sorted(dirs(h)) if not parts(p)&parts(me) and p not in pool][:4]
        for _ in range(50):
            d=R.sample(pool,3)
            if not any(parts(a)&parts(b) for a in d for b in d if a!=b): break
        a,o=opts(me,d,lambda p,lg:EP[p]['n'][lg])
        add('tv-07',{'type':'identify','level':LV(w),'who':1,'answer':a,**{lg:{'q':stemq('07',w,lg),'opts':o[lg],'exp':exp(w,lg),'detail':[gs(g,lg)]} for lg in LG}},w,g)
# 08 country, regional groups
for g in NG:
    if g not in PLACE: continue
    for x in games[g]:
        w=EW[x]
        cs=PLACE[g]; assert w['ct'] in cs,(x,w['ct'])
        a,o=opts(w['ct'],R.sample([c for c in cs if c!=w['ct']],3),ctn)
        add('tv-08',{'type':'identify','level':LV(w),'answer':a,**{lg:{'q':stemq('08',w,lg),'opts':o[lg],'exp':exp(w,lg),'detail':[gs(g,lg)]} for lg in LG}},w,g)
# 09 how was the picture made?
for g in NG:
    for x in games[g]:
        w=EW[x]; tk=TK[x]
        if main[x]!=g or not w.get('img') or w.get('pt') or tk=='tv-aud': continue
        pool=[k for k in T if k!=tk and k not in T[tk][2] and k!='tv-aud']
        if len(pool)<3: pool=[k for k in T if k!=tk and k not in T[tk][2]]
        a,o=opts(tk,R.sample(pool,3),lambda k,lg:T[k][0][LG.index(lg)])
        add('tv-09',{'type':'identify','level':LV(w),'answer':a,**{lg:{'q':{'tr':'Bu iş en çok hangi yolla kurulmuş?','fr':'Sur quel procédé cette œuvre repose-t-elle surtout ?','en':'Which method is this work mainly built on?'}[lg],'opts':o[lg],'exp':T[tk][1][i]+' '+exp(w,lg),'detail':[gs(g,lg)]} for i,lg in enumerate(LG)}},w,g)
j=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
open(REPO+'/data/sorular-tv.js','w',encoding='utf8').write('window.BANKP=(window.BANKP||[]).concat('+j(OUT)+');\n')
open(REPO+'/data/katalog.js','w',encoding='utf8').write('window.CATALOG_DATA='+j(C)+';\n')
tech={k:{'m':'tvradio',**{lg:v[0][i] for i,lg in enumerate(LG)},**{'x'+lg:v[1][i] for i,lg in enumerate(LG)}} for k,v in T.items()}
info={c['g']:{'yr':c['yr'],**{lg:c['i'][lg] for lg in LG}} for c in CLS}
open(REPO+'/data/tvradyo30.js','w',encoding='utf8').write('window.TVR30='+j({'clusters':CLS,'notes':{**NOTE,**CAPT},'near':NEAR,'thumbs':TH,'tech':tech,'conf':{k:v[2] for k,v in T.items()},'tk':TK,'views':VW,'ct':{k:dict(zip(LG,v)) for k,v in CT.items()},'info':info,'place':PLACE,'also':{x:sorted(also(x)-{main[x]}) for x in new}})+';\n')
print(Counter(q['id'][:5] for q in OUT),len(OUT),'eser',len(C['works']),'kisi',len(C['people']),'yeni',len(new),'gorselli',sum(1 for x in new if EW[x].get('img')),'ek gorselli',len(VW)); print({c['g']:len(c['core'])+len(c['w2'])+len(c['w3']) for c in CLS}); print('konum',Counter(q.get('answer') for q in OUT))
