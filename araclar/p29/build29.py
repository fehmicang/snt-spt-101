"""Parti 29 (v41): 193 video games, 20 clusters, questions vg-01..vg-09. Run AFTER p28/build28.py (reads its data/katalog.js).
Images are only linked (Steam store / Wikipedia), never copied. Writes data/katalog.js, data/sorular-oyun.js, data/oyunlar29.js."""
import json,os,re,sys,random,unicodedata
from collections import Counter
D=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.abspath(D+'/../..'); sys.path.insert(0,D)
from groups29 import G as NG,OLD,NEAR,CT,REGG,T
LG=('tr','fr','en'); rd=lambda f:open(f'{D}/{f}',encoding='utf8').read()
s=open(REPO+'/data/katalog.js',encoding='utf8').read(); C=json.loads(s[s.index('=')+1:].rstrip().rstrip(';')); G=C['groups']; EW={w['id']:w for w in C['works']}; EP={p['id']:p for p in C['people']}
assert 'vgearly' not in G,'run build28.py first'
slug=lambda n:re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',n.replace('ı','i').replace('ø','o').replace('ł','l').replace('Ł','L')).encode('ascii','ignore').decode().lower()).strip('-')
join=lambda n,lg:n.replace(' & ',{'tr':' ve ','fr':' et ','en':' and '}[lg]) if n.count(' & ')<2 else ', '.join(n.split(' & ')[:-1])+{'tr':' ve ','fr':' et ','en':' and '}[lg]+n.split(' & ')[-1]
REG={'asia':'jp cn tw kr id my ph vn','southasia':'in','americas':'br ar cl pe ec mx','namerica':'us ca','oceania':'au nc','africa':'cm za','middleeast':'ir ps','anatolia':'tr'}; REG={c:r for r,l in REG.items() for c in l.split()}
RT={'europe':'r-europe','namerica':'r-namerica','asia':'r-fareast','southasia':'r-southasia','americas':'r-latam','africa':'r-africa','oceania':'r-other','middleeast':'r-islam','anatolia':'r-anatolia'}
WOMEN=set('Kim Swift,Auriea Harvey & Michaël Samyn,Senta Jakobsen,Anna Anthropy,Nina Freeman,Jenny Jiao Hsia & AP Thomson,Nathalie Lawhead,Maddy Thorson,Brigitta Rena,Elizabeth LaPensée,Dona Bailey & Ed Logg,Katie Chironis & Connor Fallon,Jon Ingold & Meg Jayanth'.split(','))
# ---------------- images: steam lists by (normalised) title, wiki list by slug
nt=lambda t:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower())
ALIAS={'okamihd':'okami','samorost1':'samorost','mystmasterpieceedition':'myst','controlultimateedition':'control','whatremainsofedithfinch':'edith-finch','gettingoveritwithbennettfoddy':'getting-over-it','rezinfinite':'rez','moon':'moon-remix-rpg','katamaridamacyreroll':'katamari-damacy','behindtheframethefinestscenery':'behind-the-frame','gujian3':'gujian-3','neveralonekisimaingitchuna':'never-alone','hellbladesenuassacrifice':'hellblade'}
rows=[]; grp=None; GT={}
for f in ('g1.txt','g2.txt','g3.txt','g4.txt'):
    for l in rd(f).strip().split('\n'):
        if l[0]=='@': grp=l[1:]; continue
        a=l.split('|'); assert len(a)==10,l; rows.append((grp,a)); GT[nt(a[1])]=a[0]
STEAM={}; bad=[]
for f in ('steam1.txt','steam2.txt'):
    for l in rd(f).strip().split('\n'):
        n,i,p=l.split('|'); k=nt(n)
        if (f=='steam1.txt' and k in ('dandara','innchanted')) or k in ('sportsfriends','terranova'): continue
        sl=ALIAS.get(k) or GT.get(k)
        ex=sl
        if not sl:
            c=[v for t,v in GT.items() if t.startswith(k[:9]) or (len(t)>6 and k.startswith(t))] or [v for v in GT.values() if nt(v) in k and len(nt(v))>4]
            sl=c[0] if len(set(c))==1 else None
        if not sl: bad.append((n,i)); continue
        if not ex: print('   ~',n,'->',sl)
        if p.split(): STEAM[sl]=(i,p.split())
print('steam eslesmeyen:',bad)
WIKI={}
for l in rd('wiki.txt').strip().split('\n'):
    a,u,pg,lic,art=(l.split('|')+['']*5)[:5]; a={'parappa':'parappa-the-rapper','mcdonalds-game':'mcdonalds-video-game'}.get(a,a); WIKI.setdefault(a,[]).append((u,pg,lic,art))
TI=set('otocky the-neverhood echochrome every-day-the-same-dream phone-story dys4ia cart-life seaman liyla lale-savascilari kabus-22 thunderbird-strike electroplankton computer-space'.split())
SB='https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/'
games={}; main={}; NOTE={}; TK={}; VW={}; new=[]; byname={p['n']['en']:p for p in C['people']}; noimg=[]; SL={}
for g,(o,n,se) in NG.items():
    N=dict(zip(LG,n)); ys=[int(a[2]) for gg,a in rows if gg==g]; G[g]={'k':'smov','o':o,'y':[min(ys),max(ys)],'yr':re.search(r'\((.+)\)',n[2]).group(1),'art':'videogames','n':N,'s':{lg:N[lg]+(' : ' if lg=='fr' else ': ')+t for lg,t in zip(LG,se)}}; games[g]=[]
for grp,a in rows:
    sl,ti,y,who,ct,lv,tk,*nn=a; y=int(y); wid='w:'+sl; 
    if wid in EW: wid='w:'+sl+'-game'
    assert wid not in EW,wid; assert ct in CT,ct; assert tk in T,tk
    per='postwar' if y<1980 else 'contemporary'; r=REG.get(ct,'europe'); w={'id':wid,'t':{'en':ti,'tr':ti,'fr':ti},'y':y,'yp':1,'m':'videogames','r':r,'g':[per,grp],'lv':int(lv),'q':[],'pl':{},'src':'H:vg-'+sl,'ct':ct,'tp':['videogames',per,RT[r],grp]}
    kind,nmx=who[0],who[2:]
    if kind=='P':
        en=join(nmx,'en'); p=byname.get(en)
        if not p:
            pid='p:'+slug(nmx); pid+='-game' if pid in EP else ''; p={'id':pid,'n':{lg:join(nmx,lg) for lg in LG},'w':[],'g':[],'m':['videogames'],'by':None,'y':y,'role':'designer'}; C['people'].append(p); EP[pid]=p; byname[en]=p
        if 'videogames' not in p['m']: p['m'].append('videogames')
        if nmx in WOMEN: p['f']=1; w['women']=1; w['tp'].append('women')
        w['c']=[p['id']]; p['w'].append(wid)
        for gg in (per,grp):
            if gg not in p['g']: p['g'].append(gg)
    else: w['cul']={lg:join(nmx,lg) for lg in LG}
    im=[]
    if sl in STEAM and sl not in ('another-world','silent-hill-2'):
        i,ps=STEAM[sl]; im=[SB+i+'/'+x for x in ps]; link=f'https://store.steampowered.com/app/{i}/'; cr=('© '+join(nmx,'en'),'© rights holders · Steam','Steam')
    elif sl in WIKI:
        u=WIKI[sl]; im=[x[0] for x in u]; link=u[0][1]; free=re.search('CC|Public|PD',u[0][2] or ''); cr=((u[0][3] or '').strip()[:60] or '© '+join(nmx,'en'),(u[0][2] if free else '© rights holders · Wikipedia'),'Wikipedia')
    if sl=='electroplankton': im=im[:1]
    if im:
        w['img']={'src':im[0],'link':link,'credit':cr[0],'lic':cr[1],'from':cr[2]}
        if im[1:]: VW[wid]=[im,link,cr[1]]
    else: noimg.append(sl)
    if sl in TI: w['ti']=1
    C['works'].append(w); EW[wid]=w; new.append(wid); SL[wid]=sl; games[grp].append(wid); main[wid]=grp; NOTE[wid]=dict(zip(LG,nn)); TK[wid]=tk
W=lambda sl:bysl0[sl]
bysl0={v:k for k,v in SL.items()}
for g,L in OLD.items():
    for sl in L:
        w=EW[W(sl)]; games[g].append(w['id'])
        for k in ('g','tp'): w[k].append(g)
        if w.get('c'): EP[w['c'][0]]['g'].append(g)
print('gorselsiz:',noimg,'kullanilmayan wiki:',[k for k in WIKI if 'w:'+k not in EW and 'w:'+k+'-game' not in EW])
# ---------------- clusters
CLS=[]
for f in ('c1.txt','c2.txt'):
    for blk in rd(f).split('\n@'):
        L=blk.strip().lstrip('@').split('\n'); cid,g,yr,rep,reg,core=L[0].split('|'); X={}
        for l in L[1:]:
            k,v=l.split(': ',1)
            if '.' in k: a,lg=k.split('.'); X.setdefault(a,{})[lg]=v
            else: X[k]=W(v)
        c={'id':cid,'g':g,'yr':yr,'rep':W(rep),'region':reg,'core':[W(x) for x in core.split(',')],'i':X['i'],'d':[X['d']],'sum':X['s'],'cs':[{'h':X['h1'],'t':X['t1'],'w':X['w1']},{'h':X['h2'],'t':X['t2'],'w':X['w2']}],'kind':'trad','br':'videogames','a':[],'sig':{},'n':G[g]['n']}
        for x in c['core']+[c['rep'],X['w1'],X['w2']]: assert x in games[g],(cid,x); assert EW[x].get('img'),x
        assert yr==G[g]['yr'],(cid,yr,G[g]['yr'])
        rest=sorted([EW[x] for x in games[g] if x not in c['core'] and EW[x].get('img')],key=lambda w:(w['lv'],w['y'])); k=max(3,round(len(rest)*.5)); c['w2']=[w['id'] for w in rest[:k]]; c['w3']=[w['id'] for w in rest[k:]]; CLS.append(c)
assert {c['g'] for c in CLS}==set(NG)
TH={c['id']:re.sub(r'\.1920x1080\.jpg',r'.600x338.jpg',EW[c['rep']]['img']['src']) for c in CLS}
# ---------------- which groups would ALSO be a fair answer for a game (never used as distractors)
ALSO={k:v.split() for k,v in {'marble-madness':'vgimposs vgarch','tetris':'vgart','another-world':'vglit','gris':'vgself vgpaint vgart','spiritfarer':'vgself','neverending-nightmares':'vgself','okami':'vgpaint vgjap','gorogoa':'vgimposs vglit','child-of-light':'vgpaint vglit','dujanah':'vgpol vgself vgart','samorost':'vgart vgwalk','hylics':'vgart','the-dream-machine':'vglit','the-unfinished-swan':'vgart vgimposs vgwalk vglit','11-11-memories-retold':'vgpol vglit','rock-of-ages':'vgart','the-masters-pupil':'vgimposs','pentiment':'vglit','dordogne':'vgself vgwalk','eastshade':'vgpaint','proteus':'vgsound vgart','flower':'vgart','gone-home':'vgself vglit','edith-finch':'vglit vgself','dear-esther':'vglit vgart','firewatch':'vglit','journey':'vgwalk vgart','night-in-the-woods':'vgself','the-stanley-parable':'vgart vgwalk vgimposs','kentucky-route-zero':'vgart vgwalk','80-days':'vgpol','norco':'vgself vgpol','disco-elysium':'vgpaint vgpol','everything-is-going-to-be-ok':'vgself','passage':'vgself','the-marriage':'vgself','every-day-the-same-dream':'vgpol vgself','the-graveyard':'vgwalk','the-path':'vgwalk vglit','luxuria-superbia':'vgsound','braid':'vgpaint vgimposs vglit','mountain':'vgwalk','everything':'vgwalk','flow':'vgsound','long-march-restart':'vgpol','painstation':'vgearly','world-of-horror':'vglit vghand','genesis-noir':'vglit vgsound','closure':'vgimposs','limbo':'vghand','vib-ribbon':'vgart vgmono','electroplankton':'vgart','otocky':'vgart','panoramical':'vgart vgwalk','fract-osc':'vgimposs','bury-me-my-love':'vgself vglit','mcdonalds-video-game':'vgart','phone-story':'vgart','papers-please':'vglit','attentat-1942':'vglit','dys4ia':'vgart','cart-life':'vgpol vgmono vgart','cibele':'vgart','1000xresist':'vglit vgpol','hellblade':'vgsound','papo-and-yo':'vgarch','lsd-dream-emulator':'vgart vgwalk','yume-nikki':'vgart vgwalk','moon-remix-rpg':'vgcraft vgart','boku-no-natsuyasumi':'vgwalk vgself','seaman':'vgart','townscaper':'vgart','naissancee':'vgwalk vgmono','myst':'vgwalk vglit','ico':'vgwalk','shadow-of-the-colossus':'vgwalk','manifold-garden':'vgart','antichamber':'vgart','monument-valley':'vgart','echochrome':'vgart vgmono','the-bridge':'vghand','viewfinder':'vgart'}.items()}
bysl={SL[x]:x for x in new}; print('ad cakismasi',[x for x in new if x!='w:'+SL[x]])
for k in ALSO: assert k in bysl,k
TKG={'vg-hand':['vghand'],'vg-wat':['vghand','vgpaint'],'vg-clay':['vgcraft'],'vg-col':['vgcraft'],'vg-mono':['vgmono'],'vg-snd':['vgsound']}
def also(x):
    w=EW[x]; r=set(ALSO.get(SL[x],()))|set(TKG.get(TK[x],()))|{g for g in w['g'] if g in NG}
    if main[x]=='vgarch' or main[x]=='vgimposs': r|={'vgimposs','vgarch'}
    if w['ct']=='jp': r.add('vgjap')
    return r
TOP=[g for g in NG if g not in REGG|{'vgchina'}]; RG=[g for g in NG if g in REGG|{'vgchina'}]
# ---------------- questions
R=random.Random(2929); T0=1799900000000; OUT=[]; E0={'tr':'','fr':'','en':''}
nm=lambda g,lg:G[g]['n'][lg]; gs=lambda g,lg:G[g]['s'][lg]; ttl=lambda w,lg:w['t'][lg]
def whon(w,lg): return EP[w['c'][0]]['n'][lg] if w.get('c') else w['cul'][lg]
def exp(w,lg): t,d,y=ttl(w,lg),whon(w,lg),w['y']; return ({'tr':f"Oyun: '{t}' ({y}), yapan: {d}. ",'fr':f"C'est « {t} », de {d} ({y}). ",'en':f"This is '{t}' by {d} ({y}). "}[lg]+NOTE[w['id']][lg]).strip()
def add(pre,q,w=None,g=None,pic=True):
    n=sum(1 for x in OUT if x['id'].startswith(pre+'-')); q={'type':q.pop('type'),'level':q.pop('level',3),**q}; q.setdefault('era',E0); q['region']='world'; q['medium']='videogames'; tp=(w or {}).get('tp',[])
    q['tags']=list(w['g']) if w else [g]; q['topics']=list(dict.fromkeys(['videogames']+list(tp)+([g] if g else []))); q['search']={'commons':'','wiki':{'en':''}}; q['id']=f'{pre}-{n}'; q['t']=T0+len(OUT)
    if w:
        q['refs']=[w['id']]; q['year']=w['y']
        if pic and w.get('img'): q['img']=w['img']; q['ik']=w['src']
        else: q['noimg']=1
        w['q'].append(q['id'])
    for lg in LG: q[lg].setdefault('detail',[])
    OUT.append(q); return q
def opts(corr,dist,lab):
    o=[corr]+dist; assert len(dist)==3; R.shuffle(o); L={lg:[lab(x,lg) for x in o] for lg in LG}
    for lg in LG: assert len(set(L[lg]))==4,L[lg]
    return o.index(corr),L
LV=lambda w:min(6,w['lv']+1)
parts=lambda p:set(re.split(r', | and ',EP[p]['n']['en']))
# 01 which field
for g in NG:
    for x in games[g]:
        if main[x]!=g: continue
        w=EW[x]; no=also(x)|{g}; pool=[h for h in (RG if g in RG else TOP) if h not in no]; near=[h for h in NEAR[g] if h in pool]; R.shuffle(near); far=[h for h in pool if h not in near]; d=(near[:2]+R.sample(far,min(len(far),3)))[:3]; a,o=opts(g,d,nm)
        add('vg-01',{'type':'identify','level':LV(w),'mov':1,'answer':a,**{lg:{'q':{'tr':'Bu oyun hangi gruba ait?','fr':'À quel groupe appartient ce jeu ?','en':'Which group does this game belong to?'}[lg],'opts':o[lg],'exp':exp(w,lg),'detail':[gs(g,lg)]} for lg in LG}},w,g)
# 02 from the description to the game
STOP=set('the a an of in and le la les un une des du de et bir ve ile sur pour with without that this cette est not game games'.split())
LEAK={'flower','shadow-of-the-colossus','the-path','the-bridge','night-in-the-woods','mountain','despelote'}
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
        add('vg-02',{'type':'mcq','level':LV(w),'answer':a,**{lg:{'q':{'tr':'Bu hangi oyun? “%s”','fr':'Quel est ce jeu ? « %s »','en':'Which game is this? “%s”'}[lg]%cl[lg],'opts':o[lg],'exp':exp(w,lg),'detail':[gs(g,lg)]} for lg in LG}},w,g,pic=not w.get('ti'))
print('02 atlanan',len(skip),skip)
# 03 odd one out
used=set()
for g in NG:
    for k in range(2):
        th=R.sample(games[g],3); cand=[(h,z) for h in NEAR[g] for z in games[h] if main[z]==h and g not in also(z) and z not in used and not (g in RG and h in RG and False)]; h,odd=R.choice(cand); used.add(odd); a,o=opts(odd,th,lambda z,lg:ttl(EW[z],lg))
        q=add('vg-03',{'type':'mcq','level':3+k,'noimg':1,'answer':a,**{lg:{'q':{'tr':f'Hangi oyun bu gruba ait değil: {nm(g,lg)}?','fr':f"Quel jeu n'appartient pas à ce groupe : {nm(g,lg)} ?",'en':f'Which game does not belong to this group: {nm(g,lg)}?'}[lg],'opts':o[lg],'exp':f"{ttl(EW[odd],lg)} ({whon(EW[odd],lg)}, {EW[odd]['y']}): {nm(h,lg)}. "+'; '.join(f"{ttl(EW[z],lg)} ({whon(EW[z],lg)}, {EW[z]['y']})" for z in th)+f': {nm(g,lg)}.','detail':[gs(g,lg)]} for lg in LG}},None,g); q['refs']=th+[odd]
# 04 match: game -> maker (people only), or game -> country in the regional groups
ctn=lambda c,lg:CT[c][LG.index(lg)]
for g in NG:
    if g in REGG: who=lambda x,lg:ctn(EW[x]['ct'],lg); stem=('Oyunları yapıldıkları ülkeyle eşleştir.','Associe chaque jeu à son pays de création.','Match each game with the country where it was made.'); pool=list(games[g])
    else: who=lambda x,lg:whon(EW[x],lg); stem=('Oyunları yaratıcılarıyla eşleştir.','Associe chaque jeu à ses créateurs.','Match each game with its makers.'); pool=[x for x in games[g] if EW[x].get('c') and EW[x]['lv']<=4]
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
        q=add('vg-04',{'type':'match','level':3+k,'noimg':1,**{lg:{'q':stm[lg],'left':[f"{ttl(w,lg)} ({w['y']})" for w in ws],'right':[who(w['id'],lg) for w in ws],'notes':[NOTE[w['id']][lg] for w in ws],'exp':f'{nm(g,lg)}. '+'; '.join(f"{ttl(w,lg)} = {who(w['id'],lg)}" for w in ws)+'.'} for lg in LG}},None,g); q['refs']=sel
# 05 order
for g in NG:
    ys={}
    for x in sorted(games[g],key=lambda x:EW[x]['lv']): ys.setdefault(EW[x]['y'],x)
    yy=sorted(ys)
    if len(yy)<4: print('05 yok',g); continue
    best=max((sorted(R.sample(yy,4)) for _ in range(40)),key=lambda s:min(b-a for a,b in zip(s,s[1:]))); ws=[EW[ys[y]] for y in best]
    q=add('vg-05',{'type':'order','level':4,'noimg':1,'years':[str(y) for y in best],**{lg:{'q':{'tr':'Bu oyunları eskiden yeniye sırala.','fr':'Classe ces jeux du plus ancien au plus récent.','en':'Put these games in order, oldest first.'}[lg],'items':[ttl(w,lg) for w in ws],'exp':' → '.join(f"{ttl(w,lg)} ({w['y']})" for w in ws)+f'. {nm(g,lg)}.'} for lg in LG}},None,g); q['refs']=[w['id'] for w in ws]
# 06 hand-written
S3=lambda t:[x.strip() for x in t.split('||')]
for blk in rd('qhand29.txt').strip().split('\n#'):
    L=blk.strip().lstrip('#').split('\n'); h=L[0].split(); ty,lv,g=h[0],int(h[1]),h[2]; f={k:[S3(l[2:]) for l in L[1:] if l.startswith(k+':')] for k in 'qoec'}; q={'type':ty,'level':lv,'noimg':1}
    if ty=='clues':
        a,o=opts(g,R.sample(NEAR[g],3),nm); q['answer']=a; q['mov']=1; c=[c for c in CLS if c['g']==g][0]
        for i,lg in enumerate(LG): q[lg]={'q':{'tr':'Ben hangi oyun grubuyum?','fr':'Quel groupe de jeux suis-je ?','en':'Which group of games am I?'}[lg],'clues':[x[i] for x in f['c']],'opts':o[lg],'exp':{'tr':'Cevap: ','fr':'Réponse : ','en':'Answer: '}[lg]+nm(g,lg)+'. '+c['sum'][lg],'detail':[gs(g,lg)]}
    else:
        O=f['o'][0]; O=O*3 if len(O)==1 else O; oo=[[y.strip() for y in x.split(' ; ')] for x in O]; ix=[0,1,2,3]; R.shuffle(ix); q['answer']=ix.index(0)
        for i,lg in enumerate(LG): q[lg]={'q':f['q'][0][i],'opts':[oo[i][j] for j in ix],'exp':f['e'][0][i],'detail':[gs(g,lg)]}
    add('vg-06',q,None,g)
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
        add('vg-07',{'type':'identify','level':LV(w),'who':1,'answer':a,**{lg:{'q':{'tr':'Bu oyun kimin adıyla anılır?','fr':'À qui doit-on ce jeu ?','en':'Who is this game associated with?'}[lg],'opts':o[lg],'exp':exp(w,lg),'detail':[gs(g,lg)]} for lg in LG}},w,g)
# 08 country, regional groups
for g in NG:
    if g not in REGG: continue
    cts={EW[x]['ct'] for x in games[g]}|({'cl','pe','mx'} if g=='vglat' else set())|({'tw','my','ph'} if g=='vgsea' else set())
    for x in games[g]:
        w=EW[x]
        if g=='vgafr': cs=['cm','za','gb','us']
        else: cs=sorted(cts)
        a,o=opts(w['ct'],R.sample([c for c in cs if c!=w['ct']],3),ctn)
        add('vg-08',{'type':'identify','level':LV(w),'answer':a,**{lg:{'q':{'tr':'Bu oyun hangi ülkede yapıldı?','fr':'Dans quel pays ce jeu a-t-il été créé ?','en':'In which country was this game made?'}[lg],'opts':o[lg],'exp':exp(w,lg),'detail':[gs(g,lg)]} for lg in LG}},w,g)
# 09 how was the picture made?
for g in NG:
    for x in games[g]:
        w=EW[x]; tk=TK[x]
        if main[x]!=g or not w.get('img') or w.get('ti') or tk in ('vg-3d','vg-poly','vg-txt','vg-snd'): continue
        pool=[k for k in T if k!=tk and k not in T[tk][2] and k not in ('vg-snd','vg-txt')]
        if len(pool)<3: pool=[k for k in T if k!=tk and k not in T[tk][2]]
        a,o=opts(tk,R.sample(pool,3),lambda k,lg:T[k][0][LG.index(lg)])
        add('vg-09',{'type':'identify','level':LV(w),'answer':a,**{lg:{'q':{'tr':'Bu oyunun dünyası en çok hangi yöntemle kuruldu?','fr':'Par quel procédé l\'univers de ce jeu est-il surtout construit ?','en':'Which method mainly builds the world of this game?'}[lg],'opts':o[lg],'exp':T[tk][1][i]+' '+exp(w,lg),'detail':[gs(g,lg)]} for i,lg in enumerate(LG)}},w,g)
j=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
open(REPO+'/data/sorular-oyun.js','w',encoding='utf8').write('window.BANKP=(window.BANKP||[]).concat('+j(OUT)+');\n')
open(REPO+'/data/katalog.js','w',encoding='utf8').write('window.CATALOG_DATA='+j(C)+';\n')
tech={k:{'m':'videogames',**{lg:v[0][i] for i,lg in enumerate(LG)},**{'x'+lg:v[1][i] for i,lg in enumerate(LG)}} for k,v in T.items()}
info={c['g']:{'yr':c['yr'],**{lg:c['i'][lg] for lg in LG}} for c in CLS}
open(REPO+'/data/oyunlar29.js','w',encoding='utf8').write('window.OYUN29='+j({'clusters':CLS,'notes':NOTE,'near':NEAR,'thumbs':TH,'tech':tech,'conf':{k:v[2] for k,v in T.items()},'tk':TK,'views':VW,'ct':{k:dict(zip(LG,v)) for k,v in CT.items()},'info':info,'reg':sorted(REGG),'also':{x:sorted(also(x)-{main[x]}) for x in new}})+';\n')
print(Counter(q['id'][:5] for q in OUT),len(OUT),'eser',len(C['works']),'kisi',len(C['people']),'oyun',len(new),'gorselli',sum(1 for x in new if EW[x].get('img')),'ek gorselli',len(VW)); print({c['g']:len(c['core'])+len(c['w2'])+len(c['w3']) for c in CLS}); print('konum',Counter(q.get('answer') for q in OUT))
