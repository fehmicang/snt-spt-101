"""Parti 18: photography + new media. Reads v29 files with `git show 881d59c:<path>`; writes data/katalog.js, data/sorular-*.js, data18.json."""
import json,random,re,os,subprocess,urllib.parse
from collections import Counter
D=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.abspath(D+'/../..'); BASE='881d59c'; LG=('tr','fr','en'); R=random.Random(1818)
def orig(p): return subprocess.run(['git','-C',REPO,'show',f'{BASE}:{p}'],capture_output=True,check=True).stdout.decode('utf8')
def rd(f): return open(f'{D}/{f}',encoding='utf8').read().strip().split('\n')
s=orig('data/katalog.js'); C=json.loads(s[s.index('=')+1:].rstrip().rstrip(';')); G=C['groups']; EW={w['id']:w for w in C['works']}; EP={p['id']:p for p in C['people']}
T3=lambda t:dict(zip(LG,[x.strip() for x in t.split('|')]))
def tri(t): x=[z.strip() for z in t.split(';')]; return dict(zip(LG,x*3 if len(x)==1 else x))
# ---------- clusters and groups
CLS=[]
for blk in '\n'.join(rd('clusters18.txt')).split('\n@'):
    L=blk.lstrip('@').split('\n'); id,g,br,y0,y1,o,rep,reg,core=L[0].split('|'); f=dict(l.split(': ',1) for l in L[1:])
    n=T3(f['n']); sg=T3(f['s']); assert g not in G; y0,y1=int(y0),int(y1)
    yr=f'{y0}–{y1}'; art=br
    G[g]={'k':'smov','o':float(o),'y':[y0,y1 if br=='photo' else 2030],'yr':yr,'art':art,'n':n,'s':{lg:re.sub(r'\s*\([^)]*\)$','',n[lg])+(' : ' if lg=='fr' else ': ')+sg[lg] for lg in LG}}
    CLS.append({'id':id,'g':g,'yr':yr,'rep':'w:'+rep,'region':reg,'core':['w:'+x for x in core.split(',')],'i':T3(f['i']),'d':[T3(f['d'])],'sum':T3(f['u']),
      'cs':[{'h':T3(f['h1']),'t':T3(f['t1']),'w':'w:'+f['w1']},{'h':T3(f['h2']),'t':T3(f['t2']),'w':'w:'+f['w2']}],'kind':'trad','br':br,'a':[],'sig':{},'n':n})
BR={c['g']:c['br'] for c in CLS}
# ---------- people
for l in rd('people18.txt'):
    slug,n,by,fl=l.split('|'); pid='p:'+slug; assert pid not in EP,pid; med='newmedia' if 'm' in fl else 'photo'
    p={'id':pid,'n':tri(n),'w':[],'g':[],'m':[med],'by':int(by) if by else None,'y':None,'role':'artist' if med=='newmedia' else 'photographer'}
    if 'f' in fl: p['f']=1
    C['people'].append(p); EP[pid]=p
# ---------- works
CUL={'nasa':'NASA / ESA','eht':'Event Horizon Telescope','casasola':'Casasola Arşivi;Archives Casasola;Casasola Archive','deepdream':'DeepDream (Google)','nextrembrandt':'ING, Microsoft, TU Delft','aida':'Ai-Da projesi (Aidan Meller);Projet Ai-Da (Aidan Meller);Ai-Da project (Aidan Meller)','ccc':'Chaos Computer Club','vivid':'Vivid Sydney'}
RT={'europe':'r-europe','namerica':'r-namerica','americas':'r-latam','asia':'r-fareast','southasia':'r-southasia','islam':'r-islam','anatolia':'r-anatolia','africa':'r-africa'}
def per(y): return 'c19' if y<1900 else 'modern' if y<1945 else 'postwar' if y<1980 else 'contemporary'
def fp(f): return 'https://commons.wikimedia.org/wiki/Special:FilePath/'+urllib.parse.quote(f.replace(' ','_'))+'?width=1200'
NOTES={}; TK={}; NEW=[]; MED={}
for l in rd('works18.txt'):
    key,g,y,cre,r,lv,tk,f,t,a,b,c,pl=l.split('|'); wid='w:'+key; assert wid not in EW,wid; ap=y[0]=='~'; y=int(y.strip('~')); m=BR.get(g,'photo')
    w={'id':wid,'t':tri(t),'y':y,'m':m,'r':r,'g':[per(y),g],'lv':int(lv),'q':[],'src':wid,'img':{'src':fp(f),'link':'https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(f.replace(' ','_')),'from':'Wikimedia Commons','credit':'Image: Wikimedia Commons'}}
    if g=='f-fsa': w['g'].append('f-doc')
    if ap: w['yp']=1
    if cre[0]=='@': w['cul']=tri(CUL[cre[1:]]); w['cu']=w['cul']['en']
    else: w['c']=['p:'+cre]
    if pl: w['pl']={x:pl for x in LG}
    w['tp']=list(dict.fromkeys(w['g']+[m]+([RT[r]] if r in RT else []))); w['tk']=tk
    NOTES[wid]=dict(zip(LG,(a,b,c))); TK[wid]=tk; C['works'].append(w); EW[wid]=w; NEW.append(wid)
    for q in w.get('c',[]):
        p=EP[q]; p['w'].append(wid); p['y']=p['y'] or y
        if m not in p['m']: p['m'].append(m)
        p['g']+= [x for x in w['g'] if x not in p['g']]
RET=[]
for l in rd('retag18.txt'):
    key,g,a,b,c=l.split('|'); w=EW['w:'+key]; NOTES[w['id']]=dict(zip(LG,(a,b,c))); RET.append((w['id'],g))
    w['g'].append(g); w.setdefault('tp',list(w['g'])); w['tp'].append(g) if g not in w['tp'] else None
    for q in w.get('c') or []:
        if g not in EP[q]['g']: EP[q]['g'].append(g)
OF={g:[w['id'] for w in C['works'] if g in w['g']] for g in BR}
TH={}
for c in CLS:
    fs=OF[c['g']]
    for x in c['core']+[c['rep']]+[z['w'] for z in c['cs']]: assert x in fs,(c['id'],x)
    rest=sorted([EW[x] for x in fs if x not in c['core']],key=lambda w:(w['lv'],w['y'])); k=len(rest) if len(rest)<=4 else max(3,round(len(rest)*.5))
    c['w2']=[w['id'] for w in rest[:k]]; c['w3']=[w['id'] for w in rest[k:]]
    if EW[c['rep']].get('img'): TH[c['id']]=EW[c['rep']]['img']['src'].replace('width=1200','width=800')
    print(c['id'],len(fs),len(c['core']),len(c['w2']),len(c['w3']))
NEAR=json.load(open(D+'/near18.json')); TECH=json.load(open(D+'/tech18.json',encoding='utf8'))
for g in BR: assert len(NEAR[g])>=3 and all(x in G for x in NEAR[g]),g
# ---------- questions
OUT=[]; T0=1798400000000
def nm(g,lg): return G[g]['n'][lg]
def gs(g,lg): return G[g]['s'][lg]
def ttl(w,lg): return w['t'][lg]
def cn(w,lg): return ' & '.join(EP[c]['n'][lg] for c in w['c']) if w.get('c') else (w.get('cul') or {}).get(lg) or w.get('cu','')
def yy(w,lg): return ({'tr':'yaklaşık ','fr':'vers ','en':'c. '}[lg] if w.get('yp') else '')+str(w['y'])
def ex(w,lg): return {'tr':f"Eser: '{ttl(w,lg)}' ({yy(w,lg)}), {cn(w,lg)}.",'fr':f"C'est « {ttl(w,lg)} » ({cn(w,lg)}, {yy(w,lg)}).",'en':f"This is '{ttl(w,lg)}' ({cn(w,lg)}, {yy(w,lg)})."}[lg]
def suf(d): return {0:"'ler",10:"'lar",20:"'ler",30:"'lar",40:"'lar",50:"'ler",60:"'lar",70:"'ler",80:"'ler",90:"'lar"}[d%100]
def era(y): d=y//10*10; return {'tr':f'{d}{suf(d)}','fr':f'Années {d}','en':f'{d}s'}
def mk(o,lab): R.shuffle(o); return {lg:[lab(x,lg) for x in o] for lg in LG}
def add(pre,q,w=None,g=None):
    n=sum(x['id'].startswith(pre) for x in OUT); m=w['m'] if w else BR[g]
    q.setdefault('era',{lg:'' for lg in LG}); q['region']=w['r'] if w else 'world'; q['medium']=m
    q['tags']=[x for x in w['g']] if w else [g]; q['topics']=list(dict.fromkeys(([g] if g else [])+[BR.get(g,'photo')]+(w['tp'] if w else [])))
    q['search']={'commons':'','wiki':{'en':w.get('wk','') if w else ''}}; q['id']=f'{pre}-{n}'; q['t']=T0+len(OUT)
    if w:
        q['refs']=[w['id']]; q['year']=w['y']; q['era']=era(w['y'])
        if w.get('img'): q['img']=w['img']
        elif w.get('wk'): q['look']=w['wk']; q['search']['commons']=w['wk']
        if w['src'] in (w['id'],): w['src']=q['id']
        else: q['ik']=w['src']
        w['q'].append(q['id'])
    else: q['noimg']=1
    for lg in LG: q[lg].setdefault('detail',[])
    OUT.append(q); return q
PAIRS=[(x,g) for x in NEW for g in [next((z for z in EW[x]['g'] if z in BR),None)] if g]+RET
Q=lambda a,b,c:dict(zip(LG,(a,b,c)))
def pick(corr,dist,lab): o=[corr]+dist; t=mk(o,lab); return o.index(corr),t
WQ={'photo':Q('Bu fotoğraf hangi döneme ya da akıma ait?','À quelle période ou à quel courant appartient cette photographie ?','Which period or movement does this photograph belong to?'),
    'newmedia':Q('Bu eser hangi yeni medya alanına ait?','À quel domaine des nouveaux médias appartient cette œuvre ?','Which field of new media does this work belong to?')}
for x,g in PAIRS:
    w=EW[x]; cand=[z for z in NEAR[g] if z not in w['g']]
    a,o=pick(g,R.sample(cand,3),nm)
    add('v-01',{'type':'identify','level':min(6,w['lv']+(1 if g[0]=='f' else 0)),'mov':1,'answer':a,**{lg:{'q':WQ[BR[g]][lg],'opts':o[lg],'exp':ex(w,lg)+' '+NOTES[x][lg],'detail':[gs(g,lg)]} for lg in LG}},w,g)
# v-02 who made it?
NONAME={'frida-1932','kahlo-sisters'}
for x in NEW:
    w=EW[x]; g=next((z for z in w['g'] if z in BR),'f-doc')
    if not w.get('c'): continue
    p=w['c'][0]; pool=lambda gg:[q['id'] for q in C['people'] if q['id']!=p and w['m'] in q['m'] and any(z in q['g'] for z in gg)]
    same=pool([g]); d=R.sample(same,min(3,len(same)))
    if len(d)<3:
        ex2=[z for z in pool(NEAR.get(g,['f-fsa'])) if z not in d]; d+=R.sample(ex2,3-len(d))
    a,o=pick(p,d,lambda z,lg:EP[z]['n'][lg])
    add('v-02',{'type':'identify','level':w['lv'],'who':1,'answer':a,**{lg:{'q':Q('Bu fotoğrafı kim çekti?','Qui a pris cette photographie ?','Who took this photograph?')[lg] if w['m']=='photo' else Q('Bu eser kimin?','De qui est cette œuvre ?','Who made this work?')[lg],'opts':o[lg],'exp':ex(w,lg),'detail':[NOTES[x][lg]]} for lg in LG}},w,g)
# v-03 technique
CONF={'dag':['alb','gel','dir'],'cal':['dir','alb','gel','pla'],'dir':['cal','dag','alb','gel'],'han':['alb','col','tri','aut'],'col':['han','tri','aut'],'pla':['alb','gel','cal'],'tri':['aut','kod','han','col'],'aut':['tri','kod','han'],'kod':['tri','aut'],'pgm':['cya','gel','mon'],'mon':['gel','pgm'],'cya':['pgm'],'xra':['pgm'],'dig':['spa'],'spa':['dig'],
 'led':['lam','neo'],'neo':['led','lam'],'lam':['led','neo','map'],'prj':['map','sea','imm'],'map':['prj','imm'],'sea':['prj','map'],'imm':['map','prj','sen'],'rob':['kin'],'kin':['rob'],'sen':['imm'],'net':['sof'],'sof':['net','plo'],'plo':['sof','rob'],'vir':['imm'],'bio':[]}
for x in NEW:
    w=EW[x]; tk=w['tk']; m=w['m']
    if tk in ('alb','gel'): continue
    pool=[k for k,v in TECH.items() if v['m']==m and k!=tk and k not in CONF[tk]]
    a,o=pick(tk,R.sample(pool,3),lambda k,lg:TECH[k][lg]); g=next(z for z in w['g'] if z in BR)
    add('v-03',{'type':'identify','level':min(6,w['lv']+1),'tech':1,'answer':a,**{lg:{'q':Q('Bu fotoğraf hangi teknikle yapıldı?','Avec quelle technique cette photographie a-t-elle été réalisée ?','Which technique was used for this photograph?')[lg] if m=='photo' else Q('Bu eserin temel aracı nedir?','Quel est le moyen principal de cette œuvre ?','What is the main medium of this work?')[lg],'opts':o[lg],'exp':ex(w,lg)+' '+TECH[tk]['x'+lg],'detail':[NOTES[x][lg]]} for lg in LG}},w,g)
# v-04 odd one out, v-05 match, v-06 order
for c in CLS:
    g=c['g']; fs=OF[g]
    for k in range(2):
        th=R.sample(fs,3); og=NEAR[g][k]; cand=[w['id'] for w in C['works'] if og in w['g'] and g not in w['g'] and w['m'] in ('photo','newmedia') and not set(w['g'])&{z for t in th for z in EW[t]['g'] if z in BR}]
        if not cand: continue
        odd=R.choice(cand); a,o=pick(odd,th,lambda z,lg:ttl(EW[z],lg))
        q=add('v-04',{'type':'mcq','level':3+k,'answer':a,**{lg:{'q':Q(f'Hangisi bu gruba ait değil: {nm(g,lg)}?',f"Laquelle de ces œuvres n'appartient pas à ce groupe : {nm(g,lg)} ?",f'Which one does not belong to this group: {nm(g,lg)}?')[lg],'opts':o[lg],'exp':f"{ttl(EW[odd],lg)} ({cn(EW[odd],lg)}, {yy(EW[odd],lg)}): {nm(og,lg)}. "+'; '.join(f'{ttl(EW[z],lg)} ({cn(EW[z],lg)}, {yy(EW[z],lg)})' for z in th)+f': {nm(g,lg)}.','detail':[gs(g,lg)]} for lg in LG}},None,g); q['refs']=th+[odd]
    pool=[x for x in fs if x in NEW]; R.shuffle(pool); sel=[]; seen=set()
    for x in pool:
        w=EW[x]; k=cn(w,'en'); last=k.split()[-1].lower()
        if k in seen or any(last in ttl(w,lg).lower() for lg in LG): continue
        seen.add(k); sel.append(w)
        if len(sel)==4: break
    if len(sel)==4:
        q=add('v-05',{'type':'match','level':4,**{lg:{'q':Q('Eserleri yapanlarla eşleştir.','Associe chaque œuvre à son auteur.','Match each work with its maker.')[lg],'left':[f'{ttl(w,lg)} ({w["y"]})' for w in sel],'right':[cn(w,lg) for w in sel],'notes':[NOTES[w['id']][lg] for w in sel],'exp':f'{nm(g,lg)}. '+'; '.join(f'{ttl(w,lg)} = {cn(w,lg)}' for w in sel)+'.'} for lg in LG}},None,g); q['refs']=[w['id'] for w in sel]
    ys={}
    for x in fs: ys.setdefault(EW[x]['y'],x)
    yk=sorted(ys); best=None
    for _ in range(400):
        if len(yk)<4: break
        sm=sorted(R.sample(yk,4)); gap=min(b-a for a,b in zip(sm,sm[1:]))
        if best is None or gap>best[0]: best=(gap,sm)
    if best and best[0]>=2:
        ws=[EW[ys[y]] for y in best[1]]
        q=add('v-06',{'type':'order','level':4,'years':[str(w['y']) for w in ws],**{lg:{'q':Q('Bu eserleri eskiden yeniye sırala.','Classe ces œuvres de la plus ancienne à la plus récente.','Put these works in order, oldest first.')[lg],'items':[ttl(w,lg) for w in ws],'exp':' → '.join(f'{ttl(w,lg)} ({yy(w,lg)})' for w in ws)+f'. {nm(g,lg)}.'} for lg in LG}},None,g); q['refs']=[w['id'] for w in ws]
# v-07 hand-written
for l in rd('qhand18.txt'):
    z=l.split('|'); ty,g=z[0],z[1]; c=next(c for c in CLS if c['g']==g)
    if ty=='clues':
        a,o=pick(g,R.sample(NEAR[g],3),nm)
        q={'type':ty,'level':3,'mov':1,'answer':a,**{lg:{'q':Q('Ben hangi dönem, akım ya da alanım?','Quel courant, quelle période ou quel domaine suis-je ?','Which period, movement or field am I?')[lg],'clues':[t.strip() for t in z[2+i].split(';')],'opts':o[lg],'exp':Q('Cevap: ','Réponse : ','Answer: ')[lg]+nm(g,lg)+'. '+c['sum'][lg],'detail':[gs(g,lg)]} for i,lg in enumerate(LG)}}
        assert all(len(q[lg]['clues'])==5 for lg in LG),g
    elif ty=='mcq':
        oo=[[t.strip() for t in x.split(';')] for x in z[6:9]]; assert all(len(x)==4 for x in oo),l[:80]; ix=[0,1,2,3]; R.shuffle(ix)
        q={'type':ty,'level':int(z[2]),'answer':ix.index(0),**{lg:{'q':z[3+i],'opts':[oo[i][j] for j in ix],'exp':z[9+i],'detail':[gs(g,lg)]} for i,lg in enumerate(LG)}}
    else:
        v=z[3]=='1'; q={'type':ty,'level':int(z[2]),'answer':v,**{lg:{'q':z[4+i],'exp':Q(*(('Doğru','Vrai','True') if v else ('Yanlış','Faux','False')))[lg]+'. '+z[7+i],'detail':[gs(g,lg)]} for i,lg in enumerate(LG)}}
    add('v-07',q,None,g)
# ---------- write
json.dump({'clusters':CLS,'notes':NOTES,'thumbs':TH,'tk':TK,'tech':TECH,'near':NEAR,'conf':CONF},open(D+'/data18.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
open(REPO+'/data/katalog.js','w',encoding='utf8').write('window.CATALOG_DATA='+json.dumps(C,ensure_ascii=False,separators=(',',':'))+';\n')
RQ={}; 
for x,g in RET:
    for q in EW[x]['q']:
        if not q.startswith('v-0'): RQ.setdefault(q,set()).add(g)
allq=[]
for fn in sorted(os.listdir(REPO+'/data')):
    if not fn.startswith('sorular'): continue
    t=orig('data/'+fn); qs=json.loads(t[t.index('concat(')+7:t.rindex(')')]); ch=0
    for q in qs:
        gg=set(RQ.get(q['id'],())); rf=q.get('refs') or []
        if len(rf)==1: gg|={g for x,g in RET if x==rf[0]}
        for g in sorted(gg):
            if g not in q['topics']: q['topics'].append(g); ch+=1
    if fn=='sorular-fotograf.js': qs+=[q for q in OUT if q['medium']!='newmedia' and BR.get(q['topics'][0],'photo')=='photo']
    if fn=='sorular-yenimedya.js': qs+=[q for q in OUT if not(q['medium']!='newmedia' and BR.get(q['topics'][0],'photo')=='photo')]
    allq+=qs; open(REPO+'/data/'+fn,'w',encoding='utf8').write('window.BANKP=(window.BANKP||[]).concat('+json.dumps(qs,ensure_ascii=False,separators=(',',':'))+');\n' if ch or fn in('sorular-fotograf.js','sorular-yenimedya.js') else t); print(fn,len(qs),'retag',ch)
print(Counter(q['id'][:4] for q in OUT),len(OUT)); print('total',len(allq),len({q['id'] for q in allq}),'works',len(C['works']),'people',len(C['people']))
print({c['id']:sum(c['g'] in q['topics'] for q in allq) for c in CLS})
