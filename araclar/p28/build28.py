"""Parti 28 (v41): 172 films, 19 cinema clusters, questions s-01..s-09.
Reads the v40 files with `git show 34bf129:<path>`; writes data/katalog.js, data/sorular-*.js, data/sinema28.js.
Images: kareler28.txt  "slug|tmdb id|path path path" (first = main still). Films without a line get no image."""
import json,subprocess,os,re,sys,random,unicodedata
from collections import Counter
D=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.abspath(D+'/../..'); sys.path.insert(0,D)
from groups28 import G as NG,OLD,CRAFT,NEAR
BASE='34bf129'; LG=('tr','fr','en')
def orig(p): return subprocess.run(['git','-C',REPO,'show',f'{BASE}:{p}'],capture_output=True,check=True).stdout.decode('utf8')
def rd(f): return open(f'{D}/{f}',encoding='utf8').read()
s=orig('data/katalog.js'); C=json.loads(s[s.index('=')+1:].rstrip().rstrip(';')); G=C['groups']; EW={w['id']:w for w in C['works']}; EP={p['id']:p for p in C['people']}
RT={}
for w in C['works']:
    for t in w.get('tp') or []:
        if t.startswith('r-'): RT.setdefault(w['r'],Counter())[t]+=1
RT={r:c.most_common(1)[0][0] for r,c in RT.items()}
REG={'asia':'in bd kr hk tw jp id ph th my sg kh vn cn ir kz kg','africa':'eg dz tn ma mr ao cm ml bf sn ls','middleeast':'ps sy sa','americas':'br ar mx pe co gt cl cu','namerica':'us ca','oceania':'au nz'}
REG={c:r for r,l in REG.items() for c in l.split()}
WOMEN=set('Jeong Jae-eun,Kim Bora,Ann Hui,Yasmin Ahmad,Moufida Tlatli,Haifaa al-Mansour,Sarah Maldoror,Mati Diop,Lucrecia Martel,Claudia Llosa,Margarethe von Trotta,Ulrike Ottinger,Helma Sanders-Brahms,Gillian Armstrong,Jane Campion,Niki Caro,Maya Deren,Trinh T. Minh-ha,Forugh Farrokhzad,Agnès Varda'.split(','))
slug=lambda n:re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',n.replace('ı','i').replace('ø','o')).encode('ascii','ignore').decode().lower()).strip('-')
nz=lambda n:slug(n).replace('-','')
join=lambda n,lg:n.replace(' & ',{'tr':' ve ','fr':' et ','en':' and '}[lg]) if n.count(' & ')<2 else n
for g,(k,o,ct,n,se) in NG.items():
    assert g not in G; N=dict(zip(LG,n)); G[g]={'k':k,'o':o,'n':N,'s':{lg:N[lg]+(' : ' if lg=='fr' else ': ')+t for lg,t in zip(LG,se)},'ct':ct}
byname={nz(p['n']['en']):p for p in C['people'] if p.get('role')=='director'}
IMG={}
if os.path.exists(D+'/kareler28.txt'):
    for l in rd('kareler28.txt').strip().split('\n'):
        a,b,c=l.split('|'); IMG[a]=(int(b),c.split())
NOTE={}; films={}; new=[]; KAR={}; grp=None
for f in ('f1.txt','f2.txt'):
    for l in rd(f).strip().split('\n'):
        if l[0]=='@': grp=l[1:]; films.setdefault(grp,[]); continue
        sl,en,tr,fr,y,di,ct,lv,ntr,nfr,nen=l.split('|'); y=int(y); wid='w:'+sl; assert wid not in EW,wid; assert grp in G,grp
        p=byname.get(nz(di))
        if not p:
            pid='p:'+slug(di)
            if pid in EP: pid+='-film'
            p={'id':pid,'n':{lg:join(di,lg) for lg in LG},'w':[],'g':[],'m':['cinema'],'by':None,'y':y,'role':'director'}
            if di in WOMEN: p['f']=1
            C['people'].append(p); EP[pid]=p; byname[nz(di)]=p
        elif di in WOMEN: p['f']=1
        per='modern' if y<1946 else 'postwar' if y<1980 else 'contemporary'; r=REG.get(ct,'europe')
        w={'id':wid,'t':{'en':en,'tr':tr,'fr':fr},'y':y,'yp':1,'m':'cinema','r':r,'g':[per,grp],'lv':int(lv),'q':[],'pl':{},'src':'H:'+sl,'ct':ct,'tp':['cinema',per,RT.get(r,'r-europe'),grp],'c':[p['id']]}
        if G[grp]['k']=='cmov': w['cm']=grp
        if di in WOMEN or p.get('f'): w['women']=1; w['tp'].append('women')
        if sl in IMG:
            t,ps=IMG[sl]; w['tid']=t; w['img']={'src':f'https://image.tmdb.org/t/p/w1280/{ps[0]}.jpg','link':f'https://www.themoviedb.org/movie/{t}','credit':f'Film still: {en} ({y})','lic':'© rights holders','from':'TMDB'}
            if ps[1:]: KAR[sl]=ps
        C['works'].append(w); EW[wid]=w; new.append(wid); films[grp].append(wid); p['w'].append(wid)
        for g in (per,grp):
            if g not in p['g']: p['g'].append(g)
        NOTE[wid]={'tr':ntr,'fr':nfr,'en':nen}
for g,L in OLD.items():
    for sl in L:
        w=EW['w:'+sl]; films[g].append(w['id'])
        for k in ('g','tp'):
            if g not in w[k]: w[k].append(g)
# earlier notes (p17) for old films
ON=json.loads(rd('../p17/data17.json'))['notes']; N=dict(ON); N.update(NOTE)
# clusters
CLS=[]
for f in ('c1.txt','c2.txt','c3.txt'):
    for blk in rd(f).split('\n@'):
        L=blk.strip().lstrip('@').split('\n'); cid,g,yr,rep,reg,core=L[0].split('|'); T={}
        for l in L[1:]:
            k,v=l.split(': ',1)
            if '.' in k: a,lg=k.split('.'); T.setdefault(a,{})[lg]=v
            else: T[k]='w:'+v
        c={'id':cid,'g':g,'yr':yr,'rep':'w:'+rep,'region':reg,'core':['w:'+x for x in core.split(',')],'i':T['i'],'d':[T['d']],'sum':T['s'],'cs':[{'h':T['h1'],'t':T['t1'],'w':T['w1']},{'h':T['h2'],'t':T['t2'],'w':T['w2']}],'kind':'trad','br':'cinema','a':[],'sig':{},'n':G[g]['n']}
        fs=films[g]
        for x in c['core']+[c['rep'],T['w1'],T['w2']]: assert x in fs,(cid,x)
        rest=sorted([EW[x] for x in fs if x not in c['core']],key=lambda w:(w.get('lv',3),w['y'])); k=max(3,round(len(rest)*.5)); c['w2']=[w['id'] for w in rest[:k]]; c['w3']=[w['id'] for w in rest[k:]]; CLS.append(c)
TH={c['id']:EW[c['rep']]['img']['src'].replace('/w1280/','/w780/') for c in CLS if EW[c['rep']].get('img')}
# ---------------- questions
R=random.Random(2828); T0=1798800000000; OUT=[]; E0={'tr':'','fr':'','en':''}
def nm(g,lg): return G[g]['n'][lg]
def ttl(w,lg): return w['t'].get(lg) or w['t']['en']
def dirn(w,lg): return EP[w['c'][0]]['n'][lg] if w.get('c') else w.get('cu','')
def gs(g,lg): return G[g]['s'][lg]
def exp(w,lg): t,d,y=ttl(w,lg),dirn(w,lg),w['y']; return ({'tr':f"Film: '{t}' ({y}), yönetmen {d}. ",'fr':f"C'est « {t} », de {d} ({y}). ",'en':f"This is '{t}' by {d} ({y}). "}[lg]+N.get(w['id'],{}).get(lg,'')).strip()
def add(pre,q,w=None,g=None,pic=True):
    n=sum(1 for x in OUT if x['id'].startswith(pre+'-')); q={'type':q.pop('type'),'level':q.pop('level',3),**q}; q.setdefault('era',E0); q['region']='world'; q['medium']='cinema'; tp=(w or {}).get('tp',[])
    q['tags']=list(w['g']) if w else [g]; q['topics']=list(dict.fromkeys(['cinema']+list(tp)+([g] if g else []))); q['search']={'commons':'','wiki':{'en':''}}; q['id']=f'{pre}-{n}'; q['t']=T0+len(OUT)
    if w:
        q['refs']=[w['id']]; q['year']=w['y']
        if pic and w.get('img'): q['img']=w['img']; q['ik']=w['src']
        if w['id'] in new: w['q'].append(q['id'])
    for lg in LG: q[lg].setdefault('detail',[])
    OUT.append(q); return q
def opts(corr,dist,lab):
    o=[corr]+dist; R.shuffle(o); L={lg:[lab(x,lg) for x in o] for lg in LG}
    for lg in LG: assert len(set(L[lg]))==len(o),L[lg]
    return o.index(corr),L
LV=lambda w:min(6,(w.get('lv') or 2)+1)
reg=[c for c in CLS if G[c['g']]['k']!='craft']; cra=[c for c in CLS if c['g'] in CRAFT]
# s-01 which movement/period
for c in reg:
    g=c['g']
    for x in films[g]:
        if x not in new: continue
        w=EW[x]; a,o=opts(g,R.sample(NEAR[g],3),nm)
        add('s-01',{'type':'identify','level':LV(w),'mov':1,'answer':a,**{lg:{'q':{'tr':'Bu film hangi sinema akımına ya da dönemine ait?','fr':'À quel courant ou à quelle période du cinéma appartient ce film ?','en':'Which film movement or period does this film belong to?'}[lg],'opts':o[lg],'exp':exp(w,lg),'detail':[gs(g,lg)]} for lg in LG}},w,g)
# s-02 from the story to the film
STOP=set('the a an of in and le la les un une des du de et bir ve ile sur pour with without that this cette est not'.split())
def leaks(w,lg):
    n=N[w['id']][lg].lower(); ws=[z for z in re.findall(r"\w+",(' '.join(w['t'].values())).lower()) if len(z)>3 and z not in STOP]
    return any(z[:5] in n for z in ws)
def clean(w,lg):
    sur=[z.split()[-1].lower() for z in re.split(' and | ve | et ',dirn(w,lg))]; ss=re.findall(r'.+?[.!?»"](?=\s|$)|.+$',N[w['id']][lg]); return ' '.join(s.strip() for s in ss if not any(z in s.lower() for z in sur)).strip()
skip=[]
for c in CLS:
    g=c['g']
    for x in films[g]:
        if x not in new: continue
        w=EW[x]
        if any(leaks(w,lg) for lg in LG): skip.append(x[2:]); continue
        cl={lg:clean(w,lg) for lg in LG}
        if min(map(len,cl.values()))<55: skip.append(x[2:]); continue
        pool=sorted([EW[z] for z in films[g] if z!=x],key=lambda z:abs(z['y']-w['y'])+R.random()*8)[:6]; a,o=opts(w,R.sample(pool,3),ttl)
        add('s-02',{'type':'mcq','level':LV(w),'answer':a,**{lg:{'q':{'tr':'Bu hangi film? “%s”','fr':'Quel est ce film ? « %s »','en':'Which film is this? “%s”'}[lg]%cl[lg],'opts':o[lg],'exp':exp(w,lg),'detail':[gs(g,lg)]} for lg in LG}},w,g)
print('s-02 atlanan',len(skip),skip)
# s-03 odd one out, region clusters only
for c in reg:
    g=c['g']
    for k in range(2):
        th=R.sample(films[g],3); og=NEAR[g][k]; pool=[z['id'] for z in C['works'] if z['m']=='cinema' and og in z['g'] and g not in z['g']]; odd=R.choice(pool); a,o=opts(odd,th,lambda z,lg:ttl(EW[z],lg))
        q=add('s-03',{'type':'mcq','level':3+k,'noimg':1,'answer':a,**{lg:{'q':{'tr':f'Hangi film bu gruba ait değil: {nm(g,lg)}?','fr':f"Quel film n'appartient pas à ce groupe : {nm(g,lg)} ?",'en':f'Which film does not belong to this group: {nm(g,lg)}?'}[lg],'opts':o[lg],'exp':f"{ttl(EW[odd],lg)} ({dirn(EW[odd],lg)}, {EW[odd]['y']}): {nm(og,lg)}. "+'; '.join(f"{ttl(EW[z],lg)} ({dirn(EW[z],lg)}, {EW[z]['y']})" for z in th)+f': {nm(g,lg)}.','detail':[gs(g,lg)]} for lg in LG}},None,g); q['refs']=th+[odd]
# s-04 matching: film -> director, or film -> the person of that craft
CQ={'camcin':('Filmleri görüntü yönetmenleriyle eşleştir.','Associe chaque film à son chef opérateur.','Match each film with its cinematographer.'),'editcin':('Filmleri kurgucularıyla eşleştir.','Associe chaque film à la personne qui l\'a monté.','Match each film with its editor.'),'scorecin':('Filmleri bestecileriyle eşleştir.','Associe chaque film à son compositeur ou à sa compositrice.','Match each film with its composer.'),'setcin':('Filmleri yapım tasarımcılarıyla eşleştir.','Associe chaque film à son chef décorateur.','Match each film with its production designer.')}
for c in CLS:
    g=c['g']; cr=CRAFT.get(g); who=(lambda x,lg:join(cr[x[2:]],lg)) if cr else (lambda x,lg:dirn(EW[x],lg)); pool=[x for x in films[g] if (x[2:] in cr if cr else EW[x].get('c'))]; R.shuffle(pool); used=set()
    for k in range(2):
        sel=[]; ds=set()
        for x in pool:
            d=who(x,'en')
            if x in used or d in ds: continue
            sel.append(x); ds.add(d)
            if len(sel)==4: break
        if len(sel)<4: break
        used|=set(sel); ws=[EW[x] for x in sel]; stem=dict(zip(LG,CQ.get(g,('Filmleri yönetmenleriyle eşleştir.','Associe chaque film à son réalisateur ou à sa réalisatrice.','Match each film with its director.'))))
        q=add('s-04',{'type':'match','level':3+k,'noimg':1,**{lg:{'q':stem[lg],'left':[f"{ttl(w,lg)} ({w['y']})" for w in ws],'right':[who(w['id'],lg) for w in ws],'notes':[N.get(w['id'],{}).get(lg,'') for w in ws],'exp':f'{nm(g,lg)}. '+'; '.join(f"{ttl(w,lg)} = {who(w['id'],lg)}" for w in ws)+'.'} for lg in LG}},None,g); q['refs']=sel
# s-05 order
for c in CLS:
    g=c['g']; ys={}
    for x in films[g]: ys.setdefault(EW[x]['y'],x)
    yy=sorted(ys); best=max((sorted(R.sample(yy,4)) for _ in range(40)),key=lambda s:min(b-a for a,b in zip(s,s[1:]))); ws=[EW[ys[y]] for y in best]
    q=add('s-05',{'type':'order','level':4,'noimg':1,'years':[str(y) for y in best],**{lg:{'q':{'tr':'Bu filmleri eskiden yeniye sırala.','fr':'Classe ces films du plus ancien au plus récent.','en':'Put these films in order, oldest first.'}[lg],'items':[ttl(w,lg) for w in ws],'exp':' → '.join(f"{ttl(w,lg)} ({w['y']})" for w in ws)+f'. {nm(g,lg)}.'} for lg in LG}},None,g); q['refs']=[w['id'] for w in ws]
# s-06 hand-written
S3=lambda t:[x.strip() for x in t.split('||')]
for blk in rd('qhand28.txt').strip().split('\n#'):
    L=blk.strip().lstrip('#').split('\n'); h=L[0].split(); ty,lv,g=h[0],int(h[1]),h[2]; f={k:[S3(l[2:]) for l in L[1:] if l.startswith(k+':')] for k in 'qoec'}; q={'type':ty,'level':lv,'noimg':1}
    if ty=='clues':
        a,o=opts(g,R.sample(NEAR[g],3),nm); q['answer']=a; q['mov']=1; c=[c for c in CLS if c['g']==g][0]
        for i,lg in enumerate(LG): q[lg]={'q':{'tr':'Ben hangi akım ya da dönemim?','fr':'Quel courant ou quelle période suis-je ?','en':'Which movement or period am I?'}[lg],'clues':[x[i] for x in f['c']],'opts':o[lg],'exp':{'tr':'Cevap: ','fr':'Réponse : ','en':'Answer: '}[lg]+nm(g,lg)+'. '+c['sum'][lg],'detail':[gs(g,lg)]}
    else:
        O=f['o'][0]; O=O*3 if len(O)==1 else O; oo=[[y.strip() for y in x.split(' ; ')] for x in O]; ix=[0,1,2,3]; R.shuffle(ix); q['answer']=ix.index(0)
        for i,lg in enumerate(LG): q[lg]={'q':f['q'][0][i],'opts':[oo[i][j] for j in ix],'exp':f['e'][0][i],'detail':[gs(g,lg)]}
    add('s-06',q,None,g)
# s-07 who did this craft? (every film of the four craft clusters)
WQ={'camcin':('Bu filmin görüntü yönetmeni kim?','Qui est le chef opérateur de ce film ?','Who was the cinematographer of this film?'),'editcin':('Bu filmi kim kurguladı?','Qui a monté ce film ?','Who edited this film?'),'scorecin':('Bu filmin müziğini kim besteledi?','Qui a composé la musique de ce film ?','Who composed the music for this film?'),'setcin':('Bu filmin yapım tasarımı ya da dekorları kimin?','Qui a conçu les décors de ce film ?','Who designed the sets of this film?')}
WE={'camcin':('Görüntü yönetmeni: ','Chef opérateur : ','Cinematographer: '),'editcin':('Kurgu: ','Montage : ','Editor: '),'scorecin':('Müzik: ','Musique : ','Music: '),'setcin':('Yapım tasarımı: ','Décors : ','Production design: ')}
for g,M in CRAFT.items():
    names=sorted(set(M.values()))
    for sl,n in M.items():
        w=EW['w:'+sl]; a,o=opts(n,R.sample([z for z in names if z!=n],3),join)
        q7=add('s-07',{'type':'identify','level':LV(w),'who':1,'answer':a,**{lg:{'q':WQ[g][i],'opts':o[lg],'exp':WE[g][i]+join(n,lg)+'. '+exp(w,lg),'detail':[gs(g,lg)]} for i,lg in enumerate(LG)}},w,g); q7['topics']=[t for t in q7['topics'] if t==g or t not in CRAFT]
# s-08 in which country?
import importlib.util
CT=json.loads(rd('ulke28.json'))
for c in reg:
    g=c['g']; cts=sorted({EW[x]['ct'] for x in films[g]})
    if len(cts)<4: continue
    for x in films[g]:
        w=EW[x]
        if x not in new: continue
        a,o=opts(w['ct'],R.sample([z for z in cts if z!=w['ct']],3),lambda z,lg:CT[lg][z])
        add('s-08',{'type':'identify','level':LV(w),'answer':a,**{lg:{'q':{'tr':'Bu film hangi ülkenin sinemasından?','fr':'De quel pays vient ce film ?','en':'Which country does this film come from?'}[lg],'opts':o[lg],'exp':exp(w,lg),'detail':[gs(g,lg)]} for lg in LG}},w,g)
# s-09 who directed it? (new films outside the craft clusters)
DQ={'tr':'Bu filmin yönetmeni kim?','fr':'Qui a réalisé ce film ?','en':'Who directed this film?'}
for c in CLS:
    g=c['g']
    if g in CRAFT: continue
    near=[g]+NEAR[g]; dirs=lambda h:{EW[x]['c'][0] for x in films.get(h,[]) if EW[x].get('c')}|({z['c'][0] for z in C['works'] if z['m']=='cinema' and h in z['g'] and z.get('c')})
    for x in films[g]:
        if x not in new: continue
        w=EW[x]; me=w['c'][0]; pool=sorted(dirs(g)-{me})
        if w.get('women'): pool=[p for p in sorted(set().union(*[dirs(h) for h in near])-{me}) if EP[p].get('f')]+pool[:3] if len(pool)>2 else pool
        pool=list(dict.fromkeys(pool)); pool=[p for p in pool if not set(EP[p]['n']['en'].split(' and '))&set(EP[me]['n']['en'].split(' and '))]
        a,o=opts(me,R.sample(pool,3),lambda p,lg:EP[p]['n'][lg])
        add('s-09',{'type':'identify','level':LV(w),'who':1,'answer':a,**{lg:{'q':DQ[lg],'opts':o[lg],'exp':exp(w,lg),'detail':[gs(g,lg)]} for lg in LG}},w,g)
# ---------------- tag old questions about the old films that joined a cluster; write
f2g={}
for g,L in OLD.items():
    for sl in L: f2g.setdefault('w:'+sl,[]).append(g)
q2g={}
for x,gg in f2g.items():
    for q in EW[x]['q']: q2g.setdefault(q,set()).update(gg)
tot=0; allq=[]
for fn in sorted(os.listdir(REPO+'/data')):
    if not fn.startswith('sorular') or fn=='sorular-oyun.js': continue
    s=orig('data/'+fn); qs=json.loads(s[s.index('concat(')+7:s.rindex(')')]); ch=0
    for q in qs:
        gg=set(q2g.get(q['id'],())); rf=q.get('refs') or []
        if len(rf)==1 and rf[0] in f2g: gg|=set(f2g[rf[0]])
        if re.search('yönetmeni kim|müziğini kim|kim kurguladı',q['tr'].get('q','')): gg={g for g in gg if G[g]['k']!='craft'}  # craft clusters never ask about the director
        ad=[g for g in sorted(gg) if g not in q['topics']]
        if ad: q['topics']+=ad; ch+=1
    if fn=='sorular-sinema.js': qs+=OUT; ch+=1
    if ch: open(REPO+'/data/'+fn,'w',encoding='utf8').write('window.BANKP=(window.BANKP||[]).concat('+json.dumps(qs,ensure_ascii=False,separators=(',',':'))+');\n')
    tot+=ch; allq+=qs
j=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
open(REPO+'/data/katalog.js','w',encoding='utf8').write('window.CATALOG_DATA='+j(C)+';\n')
cr={g:{'w:'+k:{lg:join(v,lg) for lg in LG} for k,v in M.items()} for g,M in CRAFT.items()}
info={c['g']:{'yr':c['yr'],**{lg:c['i'][lg] for lg in LG}} for c in CLS}
open(REPO+'/data/sinema28.js','w',encoding='utf8').write('window.SINEMA28='+j({'clusters':CLS,'notes':NOTE,'near':NEAR,'thumbs':TH,'craft':cr,'stills':KAR,'ct':CT,'info':info})+';\n')
print(Counter(q['id'][:4] for q in OUT),len(OUT),'banka',len(allq),'tekil',len({q['id'] for q in allq}),'eser',len(C['works']),'kisi',len(C['people']),'gorselli yeni film',len(IMG),'etiket',tot)
