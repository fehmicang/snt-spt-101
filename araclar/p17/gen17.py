"""Parti 17 questions (r-01..r-08) -> data/sorular-sinema.js; also tags existing questions with the new cluster groups."""
import json,random,re,os
from build17 import *
C,CLS,films,N,B=main(); G=C['groups']; EW={w['id']:w for w in C['works']}; EP={p['id']:p for p in C['people']}
R=random.Random(1717); T0=1798200000000; OUT=[]
NEAR={'silent':['classic','poetic','neoreal','noir'],'germexp':['sovmontage','noir','poetic','neoreal'],'sovmontage':['germexp','neoreal','poetic','cenw'],'poetic':['nv','noir','germexp','neoreal'],
'classic':['newhw','silent','eumod','nv'],'noir':['germexp','poetic','nv','newhw'],'neoreal':['poetic','nv','third','cenw'],'japgold':['sinnw','classic','eumod','irannw'],'nv':['poetic','neoreal','newhw','cenw'],
'eumod':['neoreal','poetic','newhw','japgold'],'cenw':['nv','neoreal','sovmontage','third'],'third':['neoreal','cenw','irannw','trcin'],'newhw':['classic','noir','nv','eumod'],'sinnw':['japgold','irannw','newhw','third'],
'irannw':['third','sinnw','trcin','neoreal'],'trcin':['irannw','neoreal','third','cenw']}
def nm(g,lg): return G[g]['n'][lg]
def ttl(w,lg): return w['t'].get(lg) or w['t']['en']
def dirn(w,lg): return EP[w['c'][0]]['n'][lg] if w.get('c') else {'tr':'Ján Kadár ve Elmar Klos','fr':'Ján Kadár et Elmar Klos','en':'Ján Kadár and Elmar Klos'}[lg] if w['id']=='w:the-shop-on-main-street' else 'Lumière'
def exp(w,lg):
    t,d,y=ttl(w,lg),dirn(w,lg),w['y']; n=N.get(w['id'],{}).get(lg,'')
    return ({'tr':f"Film: '{t}' ({y}), yönetmen {d}. ",'fr':f"C'est « {t} », de {d} ({y}). ",'en':f"This is '{t}' by {d} ({y}). "}[lg]+n).strip()
def era(y): d=y//10*10; return {'tr':f"{d}'ler",'fr':f'Années {d}','en':f'{d}s'}
E0={'tr':'','fr':'','en':''}
def add(pre,q,w=None,g=None,imgw=True):
    n=sum(1 for x in OUT if x['id'].startswith(pre)); q={'type':q.pop('type'),'level':q.pop('level',3),**q}
    q.setdefault('era',E0); q['region']='world'; q['medium']='cinema'; tp=(w or {}).get('tp',[])
    q['tags']=[t for t in ([x for x in w['g']] if w else [g])]; q['topics']=list(dict.fromkeys(['cinema']+list(tp)+([g] if g else [])+q.pop('xt',[])))
    q['search']={'commons':'','wiki':{'en':''}}; q['id']=f'{pre}-{n}'; q['t']=T0+len(OUT)
    if w:
        q['refs']=[w['id']]; q['year']=w['y']
        if imgw: q['img']=w['img']; q['ik']=w['src']
    for lg in LG: q[lg].setdefault('detail',[])
    OUT.append(q); return q
def opts(corr,dist,lab):
    o=[corr]+dist; R.shuffle(o); return o.index(corr),{lg:[lab(x,lg) for x in o] for lg in LG}
def gs(g,lg): return G[g]['s'][lg]
LV=lambda w:min(6,(w.get('lv') or 2)+1)
g2=[(c['g'],x) for c in CLS for x in films[c['g']]]
# r-01: which movement or period? (films that had no such question yet)
for g,x in g2:
    w=EW[x]
    if any(q.startswith('x-68') for q in w['q']) : continue
    a,o=opts(g,R.sample(NEAR[g],3),nm)
    add('r-01',{'type':'identify','level':LV(w),'mov':1,'answer':a,**{lg:{'q':{'tr':'Bu film hangi sinema akımına ya da dönemine ait?','fr':'À quel courant ou à quelle période du cinéma appartient ce film ?','en':'Which film movement or period does this film belong to?'}[lg],'opts':o[lg],'exp':exp(w,lg),'detail':[gs(g,lg)]} for lg in LG}},w,g)
# r-02: which film is this the story of?
STOP=set('the a an of in and le la les un une des du de et bir ve ile'.split())
def leaks(w,lg):
    n=N[w['id']][lg].lower(); 
    ws=[z for z in re.findall(r"\w+",(ttl(w,lg)+' '+w['t']['en']).lower()) if len(z)>3 and z not in STOP]
    return any(z[:6] in n for z in ws)
def clean(w,lg):
    # drop sentences that name the film-maker
    sur=dirn(w,lg).split()[-1].lower(); ss=re.findall(r'[^.!?;]+[.!?;]+(?=\s|$)|[^.!?;]+$',N[w['id']][lg]); 
    k=[s.strip() for s in ss if sur not in s.lower()]; t=' '.join(k).strip().rstrip(';').strip(); return t if t.endswith('.') else t+'.'
for g,x in g2:
    w=EW[x]
    if x not in N or any(leaks(w,lg) for lg in LG): continue
    cl={lg:clean(w,lg) for lg in LG}
    if min(len(v) for v in cl.values())<55: continue
    pool=[EW[z] for z in films[g] if z!=x]; pool=sorted(pool,key=lambda z:abs(z['y']-w['y'])+R.random()*6)[:6]
    a,o=opts(w,R.sample(pool,3),ttl)
    add('r-02',{'type':'mcq','level':LV(w),'answer':a,**{lg:{'q':{'tr':'Bu hangi film? ','fr':'Quel est ce film ? ','en':'Which film is this? '}[lg]+({'tr':'“%s”','fr':'« %s »','en':'“%s”'}[lg]%cl[lg]),'opts':o[lg],'exp':exp(w,lg),'detail':[gs(g,lg)]} for lg in LG}},w,g)
# r-03: odd one out (titles)
for c in CLS:
    g=c['g']
    for k in range(2):
        th=R.sample(films[g],3); og=NEAR[g][k*2 if len(NEAR[g])>k*2 else 0]; odd=R.choice([z for z in films[og] if z not in films[g]])
        a,o=opts(odd,th,lambda z,lg:ttl(EW[z],lg))
        q=add('r-03',{'type':'mcq','level':3+k,'noimg':1,'answer':a,**{lg:{'q':{'tr':f'Hangi film bu gruba ait değil: {nm(g,lg)}?','fr':f'Quel film n\'appartient pas à ce groupe : {nm(g,lg)} ?','en':f'Which film does not belong to this group: {nm(g,lg)}?'}[lg],'opts':o[lg],
          'exp':f"{ttl(EW[odd],lg)} ({dirn(EW[odd],lg)}, {EW[odd]['y']}): {nm(og,lg)}. "+'; '.join(f"{ttl(EW[z],lg)} ({dirn(EW[z],lg)}, {EW[z]['y']})" for z in th)+f': {nm(g,lg)}.','detail':[gs(g,lg)]} for lg in LG}},None,g)
        q['refs']=th+[odd]
# r-04: film -> director matching, one or two per cluster
for c in CLS:
    g=c['g']; pool=[x for x in films[g] if EW[x].get('c')]; R.shuffle(pool); used=set(); 
    for k in range(2):
        sel=[]; ds=set()
        for x in pool:
            d=EW[x]['c'][0]
            if x in used or d in ds: continue
            sel.append(x); ds.add(d)
            if len(sel)==4: break
        if len(sel)<4: break
        used|=set(sel); ws=[EW[x] for x in sel]
        q=add('r-04',{'type':'match','level':3+k,'noimg':1,**{lg:{'q':{'tr':'Filmleri yönetmenleriyle eşleştir.','fr':'Associe chaque film à son réalisateur ou à sa réalisatrice.','en':'Match each film with its director.'}[lg],'left':[f"{ttl(w,lg)} ({w['y']})" for w in ws],'right':[dirn(w,lg) for w in ws],
          'notes':[N[w['id']][lg] for w in ws],'exp':f'{nm(g,lg)}. '+'; '.join(f'{ttl(w,lg)} = {dirn(w,lg)}' for w in ws)+'.'} for lg in LG}},None,g); q['refs']=sel
# r-05: chronological order inside a cluster
for c in CLS:
    g=c['g']; ys={}
    for x in films[g]: ys.setdefault(EW[x]['y'],x)
    yy=sorted(ys)
    for t in range(300):
        s=sorted(R.sample(yy,4)); 
        if min(b-a for a,b in zip(s,s[1:]))>=(3 if yy[-1]-yy[0]>=14 else 2 if yy[-1]-yy[0]>=9 else 1): break
    ws=[EW[ys[y]] for y in s]
    q=add('r-05',{'type':'order','level':4,'noimg':1,'years':[str(y) for y in s],**{lg:{'q':{'tr':'Bu filmleri eskiden yeniye sırala.','fr':'Classe ces films du plus ancien au plus récent.','en':'Put these films in order, oldest first.'}[lg],'items':[ttl(w,lg) for w in ws],'exp':' → '.join(f"{ttl(w,lg)} ({w['y']})" for w in ws)+f'. {nm(g,lg)}.'} for lg in LG}},None,g); q['refs']=[w['id'] for w in ws]
# r-06: idea slides — which movement speaks like this?
for c in CLS:
    g=c['g']
    for z in c['cs']:
        a,o=opts(g,R.sample(NEAR[g],3),nm)
        names={lg:{EP[p]['n'][lg].split()[-1].lower() for x in films[g] for p in EW[x].get('c',[])}|{w.lower() for x in films[g] for w in [ttl(EW[x],lg)]} for lg in LG}
        s={lg:[y.strip() for y in re.findall(r'[^.!?]+[.!?]+(?=\s|$)',z['t'][lg].replace('Umberto D.','Umberto D')) if not any(n in y.lower() for n in names[lg])] for lg in LG}
        L=len(s['tr'])
        if min(len(v) for v in s.values())<2: continue
        s={lg:' '.join(v[:2]) for lg,v in s.items()}
        bad=re.compile(r'Cinema Novo|Yeşilçam|Taiwan|Tayvan|Hong|Paris|Alman|German|Japon|Brez|Brés|Braz|Yeni Türk|İran|Hollywood|Polyvision|Wong|Hou |Coppola|Polon|Sol Yaka|Dvo|kara film|noir',re.I)
        if any(bad.search(v) for v in s.values()): continue
        w=EW[z['w']]
        add('r-06',{'type':'mcq','level':3,'mov':1,'answer':a,**{lg:{'q':{'tr':'Bu film dili en çok hangi akım ya da dönemi anlatır? “','fr':'Quel courant ou quelle période ce langage filmique décrit-il le mieux ? « ','en':'Which movement or period does this film language describe best? “'}[lg]+s[lg]+{'tr':'”','fr':' »','en':'”'}[lg],'opts':o[lg],'exp':f"{z['h'][lg]}: {z['t'][lg]}",'detail':[gs(g,lg)]} for lg in LG}},w,g)
# r-07: hand-written
S3=lambda t:[x.strip() for x in t.split('||')]
for blk in rd('qhand17.txt').split('\n#'):
    L=blk.strip().lstrip('#').split('\n'); h=L[0].split(); ty,lv,tps=h[0],int(h[1]),h[2].split(','); g=tps[0]
    f={k:[S3(l[2:]) for l in L[1:] if l.startswith(k+':')] for k in 'qoec'}
    q={'type':ty,'level':lv,'xt':tps[1:]}
    if ty=='clues':
        a,o=opts(g,R.sample(NEAR[g],3),nm); q['answer']=a; q['mov']=1; q['noimg']=1; c=[c for c in CLS if c['g']==g][0]
        for i,lg in enumerate(LG): q[lg]={'q':{'tr':'Ben hangi akım ya da dönemim?','fr':'Quel courant ou quelle période suis-je ?','en':'Which movement or period am I?'}[lg],'clues':[x[i] for x in f['c']],'opts':o[lg],'exp':{'tr':'Cevap: ','fr':'Réponse : ','en':'Answer: '}[lg]+nm(g,lg)+'. '+c['sum'][lg],'detail':[gs(g,lg)]}
    elif ty=='mcq':
        O=f['o'][0]; O=O*3 if len(O)==1 else O; oo=[[y.strip() for y in x.split(' ; ')] for x in O]; ix=[0,1,2,3]; R.shuffle(ix); q['answer']=ix.index(0)
        for i,lg in enumerate(LG): q[lg]={'q':f['q'][0][i],'opts':[oo[i][j] for j in ix],'exp':f['e'][0][i],'detail':[gs(g,lg)]}
    else:
        q['answer']=h[3]=='1'
        for i,lg in enumerate(LG): 
            e=f['e'][0][i]; p={'tr':('Doğru','Yanlış'),'fr':('Vrai','Faux'),'en':('True','False')}[lg][0 if q['answer'] else 1]
            q[lg]={'q':f['q'][0][i],'exp':e if e.startswith(p) else p+('. ' if True else '')+e,'detail':[gs(g,lg)]}
    if 'noimg' not in q: q['noimg']=1
    add('r-07',q,None,g)
# r-08: Yol
w=EW['w:yol']; ids=['p:serif-goren','p:zeki-okten','p:metin-erksan','p:atif-yilmaz']; a,o=opts(ids[0],ids[1:],lambda p,lg:EP[p]['n'][lg])
q=add('r-08',{'type':'identify','level':3,'who':1,'answer':a,**{lg:{'q':{'tr':'Bu filmin yönetmeni kim?','fr':'Qui a réalisé ce film ?','en':'Who directed this film?'}[lg],'opts':o[lg],'exp':exp(w,lg)+{'tr':' Senaryo ve talimatlar, o sırada cezaevinde olan Yılmaz Güney\'indir.','fr':' Le scénario et les instructions sont de Yılmaz Güney, alors en prison.','en':' The script and instructions were by Yılmaz Güney, then in prison.'}[lg]} for lg in LG}},w,'trcin'); q.pop('ik',None)
# --- tag existing questions with cluster groups
f2g={}
for g,xs in films.items():
    for x in xs: f2g.setdefault(x,[]).append(g)
q2g={}
for x,gg in f2g.items():
    for q in EW[x]['q']: q2g.setdefault(q,set()).update(gg)
tt={}
for x in f2g:
    for t in EW[x]['t'].values(): tt[t.lower()]=x
MN=[(g,re.compile(r'\b'+re.escape(n)+r'\b',re.I)) for g,n in [('nv','New Wave'),('noir','film noir'),('neoreal','neorealis[mt]'.replace('[mt]','m')),('germexp','German Expressionism'),('sovmontage','Soviet montage'),('newhw','New Hollywood'),('trcin','Yeşilçam'),('poetic','poetic realism')]]
nt=0; res={}
for fn in sorted(os.listdir(REPO+'/data')):
    if not fn.startswith('sorular'): continue
    s=orig('data/'+fn); arrs=[json.loads(m[1]) for m in re.finditer(r'concat\((\[.*?\])\);?\s*(?=window|$)',s,re.S)]; qs=[q for a in arrs for q in a]; ch=0
    for q in qs:
        gg=set(q2g.get(q['id'],()))
        rf=q.get('refs') or []
        if len(rf)==1 and rf[0] in f2g: gg|=set(f2g[rf[0]])
        if 'cinema' in q.get('topics',[]) and re.match(r'x-(74|14|17|60|61)',q['id']):
            en=q['en']; txt=en['q']+' '+str(en['opts'][q['answer']] if en.get('opts') and isinstance(q.get('answer'),int) and not isinstance(q.get('answer'),bool) else '')
            for t in re.findall(r'[“"\'«]([^”"»\']+)[”"\'»]',txt): 
                if t.lower() in tt: gg|=set(f2g[tt[t.lower()]])
            for g,r in MN:
                if r.search(txt): gg.add(g)
        if gg:
            add_=[g for g in sorted(gg) if g not in q['topics']]
            if add_: q['topics']+=add_; ch+=1
    if fn=='sorular-sinema.js': qs=[q for q in qs if not q['id'].startswith('r-0')]+OUT; ch+=1
    nt+=ch
    if ch: open(REPO+'/data/'+fn,'w',encoding='utf8').write('window.BANKP=(window.BANKP||[]).concat('+json.dumps(qs,ensure_ascii=False,separators=(',',':'))+');\n'); print(fn,len(qs),'changed',ch)
from collections import Counter
print(Counter(q['id'][:4] for q in OUT),len(OUT),'tagged',nt)
allq=[]
for fn in os.listdir(REPO+'/data'):
    if fn.startswith('sorular'): s=open(REPO+'/data/'+fn,encoding='utf8').read(); allq+=json.loads(s[s.index('concat(')+7:s.rindex(')')])
print('total',len(allq),'unique',len({q['id'] for q in allq})); print({c['id']:sum(c['g'] in q['topics'] for q in allq) for c in CLS})
