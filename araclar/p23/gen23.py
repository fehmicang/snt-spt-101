"""Parti 23: thin movements and periods. Reads v35c files with `git show fff109a:<path>`; writes data/katalog.js, data/sorular-*.js, data20.json."""
import json,random,re,os,subprocess,urllib.parse
from collections import Counter
D=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.abspath(D+'/../..'); BASE='fff109a'; LG=('tr','fr','en'); R=random.Random(2323)
def orig(p): return subprocess.run(['git','-C',REPO,'show',f'{BASE}:{p}'],capture_output=True,check=True).stdout.decode('utf8')
def rd(f): return open(f'{D}/{f}',encoding='utf8').read().strip().split('\n')
s=orig('data/katalog.js'); C=json.loads(s[s.index('=')+1:].rstrip().rstrip(';')); G=C['groups']; EW={w['id']:w for w in C['works']}; EP={p['id']:p for p in C['people']}
T3=lambda t:dict(zip(LG,[x.strip() for x in t.split('|')]))
def tri(t): x=[z.strip() for z in t.split(';')]; return dict(zip(LG,x*3 if len(x)==1 else x))
# ---------- clusters and groups
CLS=[]
for blk in '\n'.join(rd('clusters23.txt')).split('\n@'):
    L=blk.lstrip('@').split('\n'); id,g,br,y0,y1,o,rep,reg,core=L[0].split('|'); f=dict(l.split(': ',1) for l in L[1:])
    n=T3(f['n']); sg=G[g]['s']; NEWG=g not in G; assert not NEWG and G[g].get('s'),g; y0,y1=int(y0),int(y1)
    yr=f'{y0}–{y1}'; art=br
    if NEWG:
        G[g]={'k':'smov','o':float(o),'y':[y0,y1],'yr':yr,'art':art,'n':n,'s':{lg:re.sub(r'\s*\([^)]*\)$','',n[lg])+(' : ' if lg=='fr' else ': ')+sg[lg] for lg in LG}}
    CLS.append({'id':id,'g':g,'yr':yr,'rep':'w:'+rep,'region':reg,'core':['w:'+x for x in core.split(',')],'i':T3(f['i']),'d':[T3(f['d'])],'sum':T3(f['u']),
      'cs':[{'h':T3(f['h1']),'t':T3(f['t1']),'w':'w:'+f['w1']},{'h':T3(f['h2']),'t':T3(f['t2']),'w':'w:'+f['w2']}],'kind':'trad','br':br,'a':[],'sig':{},'n':n})
BR={c['g']:c['br'] for c in CLS}; PERG={'ot-classic','ot-late','seljuk','timurid','safavid','mughal'}
TMED={'r-oil':'painting','r-pas':'painting','r-wat':'painting','r-kar':'painting','r-min':'painting','r-har':'painting','r-mur':'painting','r-col':'painting','r-tah':'print','r-tas':'sculpture','r-ass':'sculpture','r-ham':'sculpture','r-bro':'sculpture','r-cin':'design','r-dok':'design','r-mob':'design','r-fot':'photo'}
MT=lambda m:{'arch':'architecture','concept':'installation'}.get(m,m)
# ---------- people
for l in rd('people23.txt'):
    slug,n,by,fl=l.split('|'); pid='p:'+slug; assert pid not in EP,pid; med=None
    p={'id':pid,'n':tri(n),'w':[],'g':[],'m':[],'by':int(by) if by else None,'y':None,'role':'photographer' if 'p' in fl else 'artist'}
    if 'f' in fl: p['f']=1
    C['people'].append(p); EP[pid]=p
# ---------- works
MOF={'painting':'painting','sculpture':'sculpture','animation':'animation','performance':'performance','installation':'concept','newmedia':'newmedia','photo':'photo'}
PF={'r':'painting','a':'animation','m':'newmedia','g':'newmedia','y':'newmedia','l':'newmedia','x':'newmedia','s':'performance','t':'concept','o':'newmedia','k':'newmedia','e':'newmedia','z':'newmedia','v':'newmedia'}
TECH={}
for l in rd('tech23.txt'):
    k,a,b,c,d,e,f=l.split('|'); TECH[k]={'m':PF.get(k.split('-')[0]) if '-' in k else 'photo','tr':a,'fr':b,'en':c,'xtr':d,'xfr':e,'xen':f}
T18=json.load(open(D+'/../p18/tech18.json',encoding='utf8')); O21=json.load(open(D+'/../p21/data21.json',encoding='utf8')); TALL={**T18,**O21['tech'],**TECH}; assert not set(TECH)&(set(T18)|set(O21['tech']))
CUL={l.split('|')[0]:l.split('|',1)[1].replace('|',';') for l in rd('cul23.txt')}
CC={l.split('|')[0]:dict(zip(LG,l.split('|')[1:])) for l in rd('../p22/countries22.txt')}
def place(w,pl):   # "city tr/fr/en@CC"
    t,cc=pl.split('@')
    if cc: w['cc']=cc
    if not t: return
    t=t.split('/'); t=dict(zip(LG,t if len(t)==3 else t*3))
    if cc: w['cc']=cc
    w['pl']={lg:t[lg]+(', '+CC[cc][lg] if cc and CC[cc][lg]!=t[lg] else '') for lg in LG}; CITY[w['id']]=t
CITY={}
RT={'europe':'r-europe','namerica':'r-namerica','americas':'r-latam','asia':'r-fareast','southasia':'r-southasia','islam':'r-islam','anatolia':'r-anatolia','africa':'r-africa','southasia':'r-southasia','oceania':'r-other','middleeast':'r-islam'}
def per(y): return 'ancient' if y<500 else 'medieval' if y<1400 else 'renaissance' if y<1600 else 'baroque' if y<1780 else 'c19' if y<1900 else 'modern' if y<1945 else 'postwar' if y<1980 else 'contemporary'
def more(r,y,g,cre): return ['chinacont'] if cre=='song-dong' else []
def fp(f): return 'https://commons.wikimedia.org/wiki/Special:FilePath/'+urllib.parse.quote(f.replace(' ','_'))+'?width=1200'
TECH=TECH; NOTES={}; NOLD=O21['notes']; TK={}; NEW=[]; MED={}
for l in rd('works23.txt'):
    key,g,y,cre,r,lv,tk,f,t,a,b,c,pl=l.split('|'); wid='w:'+key; assert wid not in EW,wid; ap=y[0]=='~'; y=int(y.strip('~')); m=TMED[tk]
    w={'id':wid,'t':tri(t),'y':y,'m':m,'r':r,'g':[per(y),*more(r,y,g,cre),g],'lv':int(lv),'q':[],'src':wid,}
    if f[:3]=='tm:':
        tid,pth=f[3:].split(':'); w['img']={'src':'https://image.tmdb.org/t/p/w1280/'+pth,'link':'https://www.themoviedb.org/'+tid,'credit':f"Film still: {w['t']['en']} ({y})",'lic':'© rights holders','from':'TMDB'}; w['tid']=int(tid.split('/')[1]); w['am']=g; w['ct']=pl[1:].lower(); w['cc']=pl[1:]; w['tq']={'a-cgi':'cgi','a-cel':'cel','a-lim':'cel','a-kes':'cutout','a-stp':'stop','a-rot':'roto','a-kar':'mixed','a-mur':'paint'}.get(tk,'drawn')
        if tid[:2]=='tv': w['tv']=1
    elif f[:3]=='wk:': w['wk']=f[3:]
    else: w['img']={'src':fp(f),'link':'https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(f.replace(' ','_')),'from':'Wikimedia Commons','credit':'Image: Wikimedia Commons'}
    if ap: w['yp']=1
    pass
    if cre[0]=='@': w['cul']=tri(CUL[cre[1:]]); w['cu']=w['cul']['en']
    else: w['c']=['p:'+x for x in cre.split('+')]
    place(w,pl)
    w['tp']=list(dict.fromkeys(w['g']+[MT(m)]+([RT[r]] if r in RT else []))); w['tk']=tk
    NOTES[wid]=dict(zip(LG,(a,b,c)));
    if tk: TK[wid]=tk
    assert not tk or tk in TALL,tk
    C['works'].append(w); EW[wid]=w; NEW.append(wid)
    for q in w.get('c',[]):
        p=EP[q]; p['w'].append(wid); p['y']=p['y'] or y
        if m not in p['m']: p['m'].append(m)
        p['g']+= [x for x in w['g'] if x not in p['g']]
RET=[]
CU3={k:dict(zip(LG,v.split('|')+[k])) for k,v in {'Mesopotamia':'Babil (Mezopotamya)|Babylone (Mésopotamie)','Nabataeans':'Nebatiler|Nabatéens','Umayyads':'Emeviler|Omeyyades','Abbasids':'Abbasiler|Abbassides','Islamic architecture':'İslam mimarlığı|Architecture islamique','Tulunids':'Tolunoğulları|Toulounides','Seljuk architecture':'Selçuklu mimarlığı|Architecture seldjoukide','Timurid architecture':'Timurlu mimarlığı|Architecture timouride','Safavid architecture':'Safevi mimarlığı|Architecture safavide','Maurya and Shunga periods':'Maurya ve Şunga dönemleri|Époques Maurya et Shunga','India':'Hindistan|Inde','Chola dynasty':'Çola Hanedanı|Dynastie Chola','Delhi Sultanate':'Delhi Sultanlığı|Sultanat de Delhi','Mughal architecture':'Babür mimarlığı|Architecture moghole','Southeast Asia':'Şailendra Hanedanı (Cava)|Dynastie Shailendra (Java)','Khmer Empire':'Khmer İmparatorluğu|Empire khmer','Japan':'Japonya|Japon','Teotihuacan':'Teotihuacan|Teotihuacan','Maya':'Mayalar|Mayas','Andean cultures':'İnkalar|Incas','Shona people':'Shona halkı|Peuple shona','Era of King Lalibela':'Kral Lalibela dönemi|Règne du roi Lalibela','Malian master masons':'Malili duvar ustaları|Maîtres maçons maliens'}.items()}
for l in rd('retag23.txt'):
    key,g,tk,a,b,c,pl=l.split('|'); w=EW['w:'+key];
    if tk: w['tk']=tk; TK[w['id']]=tk
    NOTES[w['id']]=dict(zip(LG,(a,b,c))); HAD=g in w['g']; RET.append((w['id'],g)); place(w,pl)
    if not w.get('c') and w.get('cu') and not w.get('cul') and w['cu'] in CU3: w['cul']=CU3[w['cu']]
    if not HAD: w['g'].append(g)
    if w.get('tp') and g not in w['tp']: w['tp'].append(g)   # no tp: the app builds it from the questions
    for q in w.get('c') or []:
        if g not in EP[q]['g']: EP[q]['g'].append(g)
OF={g:[w['id'] for w in C['works'] if g in w['g']] for g in G}
TH={}
for c in CLS:
    fs=OF[c['g']]
    for x in c['core']+[c['rep']]+[z['w'] for z in c['cs']]: assert x in fs,(c['id'],x)
    rest=sorted([EW[x] for x in fs if x not in c['core']],key=lambda w:(w['lv'],w['y'])); k=len(rest) if len(rest)<=4 else max(3,round(len(rest)*.5))
    c['w2']=[w['id'] for w in rest[:k]]; c['w3']=[w['id'] for w in rest[k:]]
    if EW[c['rep']].get('img'): TH[c['id']]=EW[c['rep']]['img']['src'].replace('width=1200','width=800')
    print(c['id'],len(fs),len(c['core']),len(c['w2']),len(c['w3']))
NEAR={l.split(':')[0]:l.split(':')[1].split(',') for l in rd('near23.txt')}; 
for g in BR: assert len(NEAR[g])>=3 and all(x in G for x in NEAR[g]),g
# ---------- questions
OUT=[]; T0=1798400000000
def nm(g,lg): return G[g]['n'][lg]
def gs(g,lg): return G[g]['s'][lg]
def ttl(w,lg): return w['t'][lg]
def cn(w,lg): return ' & '.join(EP[c]['n'][lg] for c in w['c']) if w.get('c') else (w.get('cul') or {}).get(lg) or w.get('cu','')
def ys(y,lg): return str(y) if y>0 else {'tr':f'MÖ {-y}','fr':f'{-y} av. J.-C.','en':f'{-y} BCE'}[lg]
def yy(w,lg): return ({'tr':'yaklaşık ','fr':'vers ','en':'c. '}[lg] if w.get('yp') else '')+ys(w['y'],lg)
def ex(w,lg): return {'tr':f"Eser: '{ttl(w,lg)}' ({yy(w,lg)}), {cn(w,lg)}.",'fr':f"C'est « {ttl(w,lg)} » ({cn(w,lg)}, {yy(w,lg)}).",'en':f"This is '{ttl(w,lg)}' ({cn(w,lg)}, {yy(w,lg)})."}[lg]
def suf(d): return {0:"'ler",10:"'lar",20:"'ler",30:"'lar",40:"'lar",50:"'ler",60:"'lar",70:"'ler",80:"'ler",90:"'lar"}[d%100]
def rom(n):
    o=''
    for v,t in((10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')):
        while n>=v: o+=t; n-=v
    return o
def era(y):
    if y<1800:
        b=y<0; n=(abs(y)-1)//100+1; th='th' if n%100 in(11,12,13) else {1:'st',2:'nd',3:'rd'}.get(n%10,'th')
        return {'tr':('MÖ ' if b else '')+f'{n}. yüzyıl','fr':rom(n)+('er' if n==1 else 'e')+' siècle'+(' av. J.-C.' if b else ''),'en':f'{n}{th} century'+(' BCE' if b else '')}
    return dec(y)
def dec(y): d=y//10*10; return {'tr':f'{d}{suf(d)}','fr':f'Années {d}','en':f'{d}s'}
def mk(o,lab): R.shuffle(o); return {lg:[lab(x,lg) for x in o] for lg in LG}
def add(pre,q,w=None,g=None):
    n=sum(x['id'].startswith(pre) for x in OUT); m=w['m'] if w else MOF[BR[g]]
    q.setdefault('era',{lg:'' for lg in LG}); q['region']=w['r'] if w else 'world'; q['medium']=m
    q['tags']=[x for x in w['g']] if w else [g]; q['topics']=list(dict.fromkeys(([g] if g else [])+[MT(w['m']) if w else BR[g]]+((w.get('tp') or w['g']+([RT[w['r']]] if w['r'] in RT else [])) if w else [])))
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
WQ={**{k:Q('Bu eser hangi akıma ait?','À quel mouvement appartient cette œuvre ?','Which movement does this work belong to?') for k in BR if k not in PERG},**{k:Q('Bu eser hangi dönemden?','De quelle période date cette œuvre ?','Which period is this work from?') for k in PERG},'animation':Q('Bu film ya da dizi hangi gruba ait?','À quel groupe appartient ce film ou cette série ?','Which group does this film or series belong to?'),'performance':Q('Bu gösteri ya da sahne işi hangi gruba ait?','À quel groupe appartient cette performance ou création scénique ?','Which group does this performance or stage work belong to?'),'installation':Q('Bu enstalasyon hangi gruba ait?','À quel groupe appartient cette installation ?','Which group does this installation belong to?'),
 'newmedia':Q('Bu iş ya da aygıt hangi yeni medya alanına ait?','À quel domaine des nouveaux médias appartient cette œuvre ou cet appareil ?','Which field of new media does this work or device belong to?'),'photo':Q('Bu fotoğraf hangi döneme ya da akıma ait?','À quelle période ou à quel courant appartient cette photographie ?','Which period or movement does this photograph belong to?')}
for x,g in PAIRS:
    w=EW[x]; cand=[z for z in NEAR[g] if z not in w['g']]; assert len(cand)>=3,(x,g)
    a,o=pick(g,R.sample(cand,3),nm)
    add('p-01',{'type':'identify','level':min(6,w['lv']+1),'mov':1,'answer':a,**{lg:{'q':WQ[g][lg],'opts':o[lg],'exp':ex(w,lg)+' '+NOTES[x][lg],'detail':[gs(g,lg)]} for lg in LG}},w,g)
# v-02 who made it?
WHO={'painting':('Bu eser kimin?','De qui est cette œuvre ?','Who made this work?'),'sculpture':('Bu eser kimin?','De qui est cette œuvre ?','Who made this work?'),'animation':('Bu animasyonun yaratıcısı ya da yönetmeni kim?','Qui a créé ou réalisé cette animation ?','Who created or directed this animation?'),'performance':('Bu iş kimin adıyla anılır?','À quel nom cette création est-elle associée ?','Whose name is linked to this work?'),'installation':('Bu enstalasyon kimin?','De qui est cette installation ?','Who made this installation?'),'newmedia':('Bu iş ya da aygıt kimin?','De qui est cette œuvre ou cet appareil ?','Who made this work or device?'),'photo':('Bu fotoğrafı kim çekti?','Qui a pris cette photographie ?','Who took this photograph?')}
WC=Counter(); NW2=NEW[:]; R.shuffle(NW2)
for x in NW2:
    w=EW[x]; g=next((z for z in w['g'] if z in BR))
    if not w.get('c') or WC[g]>=9: continue
    WC[g]+=1
    p=w['c'][0]; pool=lambda gg:[q['id'] for q in C['people'] if q['id'] not in w['c'] and w['m'] in q['m'] and any(z in q['g'] for z in gg)]
    same=pool([g]); d=R.sample(same,min(3,len(same)))
    if len(d)<3:
        ex2=[z for z in pool(NEAR.get(g)) if z not in d]; d+=R.sample(ex2,min(len(ex2),3-len(d)))
    if len(d)<3: d+=R.sample([q['id'] for q in C['people'] if q['id'] not in w['c']+d and any(z in q['g'] for z in [g]+NEAR[g])],3-len(d))
    assert len(d)==3,(x,d)
    a,o=pick(p,d,lambda z,lg:EP[z]['n'][lg])
    add('p-02',{'type':'identify','level':w['lv'],'who':1,'answer':a,**{lg:{'q':Q(*WHO[BR[g]])[lg],'opts':o[lg],'exp':ex(w,lg),'detail':[NOTES[x][lg]]} for lg in LG}},w,g)
# v-03 technique
TQ={**{k:('Bu eser nasıl yapıldı?','Avec quelle technique cette œuvre est-elle faite ?','How was this work made?') for k in('painting','sculpture')},'animation':('Bu animasyon hangi teknikle yapıldı?','Avec quelle technique cette animation est-elle faite ?','Which technique was used for this animation?'),'performance':('Bu gösterinin temel aracı hangisi?','Quel est le moyen principal de ce spectacle ?','What is the main means used in this performance?'),'installation':('Bu enstalasyonun ana malzemesi hangisi?','Quel est le matériau principal de cette installation ?','What is the main material of this installation?'),'newmedia':('Bu iş ya da aygıt neyle çalışır?','Sur quoi repose cette œuvre ou cet appareil ?','What does this work or device rely on?'),'photo':('Bu fotoğraf hangi teknikle yapıldı?','Avec quelle technique cette photographie a-t-elle été réalisée ?','Which technique was used for this photograph?')}
CF={'r-oil':['r-wat','r-mur','r-pas'],'r-pas':['r-oil','r-wat','r-kar'],'r-wat':['r-oil','r-kar','r-min','r-har'],'r-kar':['r-wat','r-har','r-tah','r-pas'],'r-min':['r-wat','r-har','r-kar','r-oil'],'r-har':['r-wat','r-kar','r-min'],'r-tah':['r-kar','r-col'],'r-col':['r-ass','r-tah','r-fot'],'r-ass':['r-col','r-ham','r-bro'],'r-ham':['r-ass','r-mob'],'r-mob':['r-ham','r-oil'],'r-bro':['r-ass'],'r-mur':['r-cin','r-oil'],'r-cin':['r-mur'],'r-tas':[],'r-dok':[],'r-fot':['r-col'],'s-acr':['s-uca','s-iki','s-atl'],'s-iki':['s-acr','s-tek'],'s-atl':['s-acr'],'s-ayk':['s-dan','s-kos','s-tek2'],'s-yer':['s-dan','s-kat'],'s-ayv':['s-dan','s-tek2'],'s-cif':['s-dan','s-don'],'s-tek2':['s-dan','s-ayv','s-ayk'],'s-rea':['s-dek','s-bos'],'s-isk':['s-bos','s-dek'],'s-bos':['s-isk','s-dek'],'s-mek':['s-dek','s-isk'],'s-kal':['s-kat'],'s-ill':[],'s-kac':['s-ill'],'s-yab':[],
't-cim':['t-bet','t-kir'],'t-kir':['t-ser','t-cim'],'t-ahs':['t-bam','t-alc'],'t-alc':['t-ahs','t-bul'],'t-bam':['t-ahs'],'t-bul':['t-alc'],'t-cop':['t-kap','t-pla'],'t-mut':['t-dem'],'t-rec':['t-pla'],'t-tas':['t-gra'],'t-sim':['t-ini','t-pla'],'t-bro':['t-pir'],'t-org':['t-ipl'],'t-sis2':['t-cam','t-kap'],'t-bis2':['t-bis'],
'm-yay':['m-kam'],'m-kam':['m-yay'],'g-far':['g-kal','g-pik'],'g-pik':['g-far'],'l-prj':['l-isi'],'l-isi':['l-prj'],'l-led':['l-suu'],'x-tup':['x-led'],'x-led':['x-tup'],'x-amp':['x-led'],
'a-lim':['a-cel','a-gra'],'a-cel':['a-lim','a-rot'],'a-gra':['a-lim','a-dij','a-cel'],'a-dij':['a-lim','a-cel','a-gra'],'a-kar':['a-rot','a-stp','a-cel'],'a-rot':['a-cel','a-kar'],'a-mur':[],'a-kes':['a-dij','a-stp'],
's-kuk':['s-mak'],'s-mak':['s-kuk'],'s-yuz':['s-mas','s-kos','s-but'],'s-mas':['s-yuz','s-kos','s-dan'],'s-kos':['s-isi','s-dan','s-mas','s-dek','s-ayk'],'s-isi':['s-kos','s-dan'],'s-but':['s-dan','s-yuz'],'s-dan':['s-isi','s-kos','s-but','s-don','s-kat','s-mas','s-dek'],'s-dek':['s-mek','s-isk','s-rea','s-bos'],'s-don':['s-dan'],'s-kat':['s-dan'],'s-dog':['s-tek'],'s-tek':['s-dog'],
't-tul':['t-kum','t-ipl'],'t-kum':['t-tul','t-ipl'],'t-ipl':['t-tul','t-kum'],'t-suu':['t-sis','t-cam'],'t-dem':['t-pir'],'t-pir':['t-dem'],'t-ayn':['t-cam','t-gra'],'t-cam':['t-ayn'],'t-gra':['t-ayn','t-bet'],'t-bet':['t-gra','t-cim'],'t-bos':['t-san'],'t-san':['t-bos'],
'o-prj':['o-kar','o-cam'],'o-kar':['o-prj'],'o-cam':['o-prj'],'k-hav':['k-ruz'],'k-ruz':['k-hav'],'v-ste':['v-gos'],'v-gos':['v-ste'],'z-ruz':['z-met'],'z-met':['z-ruz'],'chr':['alb','gel','mon'],'str':['gel']}
CONF={k:v for k,v in CF.items()}; [CONF.setdefault(k,[]) for k in TALL]
FAM={'kin':'k','chr':'ph','str':'ph'}
fam=lambda k:FAM.get(k) or (k.split('-')[0] if '-' in k else 'ph')
CT=Counter(); TG=Counter()
for x in NEW:
    w=EW[x]; tk=w['tk']; m=w['m']
    if not tk or tk in('alb','gel','s-dan','kin'): continue
    g=next(z for z in w['g'] if z in BR); CT[g,tk]+=1
    if CT[g,tk]>1: continue
    TG[g]+=1
    if TG[g]>6: continue
    pool=[k for k in TALL if fam(k)==fam(tk) and k!=tk and k not in CONF[tk] and (TALL[k]['m']==m or k in TECH or k in O21['tech'])] if tk in TECH or tk in O21['tech'] else [k for k in T18 if T18[k]['m']==m and k!=tk and k not in('alb','gel')]
    if fam(tk)=='ph': pool=[k for k in pool if k in('dag','cya','aut','xra','spa','dig','pgm','chr','str') and not (tk=='aut' and k in('tri','kod'))]
    assert len(pool)>=3,(x,tk,pool)
    a,o=pick(tk,R.sample(pool,3),lambda k,lg:TALL[k][lg]); g=next(z for z in w['g'] if z in BR)
    add('p-03',{'type':'identify','level':min(6,w['lv']+1),'tech':1,'answer':a,**{lg:{'q':Q(*TQ[BR[g]])[lg],'opts':o[lg],'exp':ex(w,lg)+' '+TALL[tk]['x'+lg],'detail':[NOTES[x][lg]]} for lg in LG}},w,g)
# v-08 which country today?
CP={'a-egy':2,'a-sel':1,'a-chn':2,'a-ind':3}
for c in CLS:
    continue
    g=c['g']; near=[EW[x].get('cc') for z in [g]+NEAR[g] for x in OF[z]]; near=[z for z in dict.fromkeys(near) if z and z in CC]
    L=[x for x in OF[g] if EW[x].get('cc') and x in NEW]; R.shuffle(L); used=Counter(); k=0
    for x in L:
        w=EW[x]; cc=w['cc']
        if used[cc]>=2 or k>=CP.get(g,4): continue
        if any(CC[cc][lg].lower()[:5] in ttl(w,lg).lower() for lg in LG): continue
        used[cc]+=1; k+=1; pool=[z for z in near if z!=cc]; a,o=pick(cc,R.sample(pool[:9],3),lambda z,lg:CC[z][lg])
        add('p-08',{'type':'identify','level':w['lv'],'where':1,'answer':a,**{lg:{'q':Q(*(('Bu yer hangi ülkede?','Dans quel pays se trouve ce lieu ?','In which country is this place?') if g=='in-env' else ('Bu film ya da dizi hangi ülkeden?','De quel pays vient ce film ou cette série ?','Which country does this film or series come from?') if BR[g]=='animation' else ('Bu gelenek hangi ülkeden?','De quel pays vient cette tradition ?','Which country does this tradition come from?')))[lg],'opts':o[lg],'exp':ex(w,lg)+' '+(w.get('pl') or CC[cc])[lg]+'.','detail':[NOTES[x][lg]]} for lg in LG}},w,g)
# v-04 odd one out, v-05 match, v-06 order
for c in CLS:
    g=c['g']; fs=OF[g]
    for k in range(2):
        th=R.sample(fs,3); og=NEAR[g][k]; cand=[w['id'] for w in C['works'] if og in w['g'] and g not in w['g'] and w['id'] in NOTES and not set(w['g'])&{z for t in th for z in EW[t]['g'] if z in BR}]
        if not cand: continue
        odd=R.choice(cand); a,o=pick(odd,th,lambda z,lg:ttl(EW[z],lg))
        q=add('p-04',{'type':'mcq','level':3+k,'answer':a,**{lg:{'q':(Q(f'Hangisi bu döneme ait değil: {nm(g,lg)}?',f"Laquelle de ces œuvres n'est pas de cette période : {nm(g,lg)} ?",f'Which one is not from this period: {nm(g,lg)}?') if g in PERG else Q(f'Hangisi bu akıma ait değil: {nm(g,lg)}?',f"Laquelle de ces œuvres n'appartient pas à ce mouvement : {nm(g,lg)} ?",f'Which one does not belong to this movement: {nm(g,lg)}?'))[lg],'opts':o[lg],'exp':f"{ttl(EW[odd],lg)} ({cn(EW[odd],lg)}, {yy(EW[odd],lg)}): {nm(og,lg)}. "+'; '.join(f'{ttl(EW[z],lg)} ({cn(EW[z],lg)}, {yy(EW[z],lg)})' for z in th)+f': {nm(g,lg)}.','detail':[gs(g,lg)]} for lg in LG}},None,g); q['refs']=th+[odd]
    modern=g!='pf-soc'; pool=[x for x in fs if x in NOTES]; R.shuffle(pool); sel=[]; seen=set()
    lab=(lambda w,lg:cn(w,lg)) if modern else (lambda w,lg:w['pl'][lg])
    for x in pool:
        w=EW[x]; k=lab(w,'en')
        if k in seen or (modern and not w.get('c')): continue
        if any(t.lower() in ttl(w,lg).lower() for lg in LG for t in ([p.split()[-1] for p in cn(w,lg).split(' & ')] if modern else re.split(r'[ ,()]+',CITY[x][lg])) if len(t)>3): continue
        seen.add(k); sel.append(w)
        if len(sel)==4: break
    if len(sel)==4:
        q=add('p-05',{'type':'match','level':4,**{lg:{'q':(Q('Eserleri yapanlarla eşleştir.','Associe chaque œuvre à son auteur.','Match each work with its maker.') if modern else Q('Gelenekleri yerleriyle eşleştir.','Associe chaque tradition à son lieu.','Match each tradition with its place.'))[lg],'left':[f'{ttl(w,lg)}'+('' if w.get('nd') else f' ({ys(w["y"],lg)})') for w in sel],'right':[lab(w,lg) for w in sel],'notes':[NOTES[w['id']][lg] for w in sel],'exp':f'{nm(g,lg)}. '+'; '.join(f'{ttl(w,lg)} = {lab(w,lg)}' for w in sel)+'.'} for lg in LG}},None,g); q['refs']=[w['id'] for w in sel]
    yd={}
    for x in fs: yd.setdefault(EW[x]['y'],x)
    yk=[] if g=='pf-soc' else sorted(yd); best=None
    for _ in range(400):
        if len(yk)<4: break
        sm=sorted(R.sample(yk,4)); gap=min(b-a for a,b in zip(sm,sm[1:]))
        if best is None or gap>best[0]: best=(gap,sm)
    if best and best[0]>=3:
        ws=[EW[yd[y]] for y in best[1]]
        q=add('p-06',{'type':'order','level':4,'years':[ys(w['y'],'en') for w in ws],**{lg:{'q':Q('Bunları eskiden yeniye sırala.','Classe du plus ancien au plus récent.','Put these in order, oldest first.')[lg],'items':[ttl(w,lg) for w in ws],'exp':' → '.join(f'{ttl(w,lg)} ({yy(w,lg)})' for w in ws)+f'. {nm(g,lg)}.'} for lg in LG}},None,g); q['refs']=[w['id'] for w in ws]
# v-07 hand-written
for l in rd('qhand23.txt'):
    z=l.split('|'); ty,g=z[0],z[1]; c=next(c for c in CLS if c['g']==g)
    if ty=='clues':
        a,o=pick(g,R.sample(NEAR[g],3),nm)
        q={'type':ty,'level':3,'mov':1,'answer':a,**{lg:{'q':(Q('Ben hangi dönemim?','Quelle période suis-je ?','Which period am I?') if g in PERG else Q('Ben hangi akımım?','Quel mouvement suis-je ?','Which movement am I?'))[lg],'clues':[t.strip() for t in z[2+i].split(';')],'opts':o[lg],'exp':Q('Cevap: ','Réponse : ','Answer: ')[lg]+nm(g,lg)+'. '+c['sum'][lg],'detail':[gs(g,lg)]} for i,lg in enumerate(LG)}}
        assert all(len(q[lg]['clues'])==5 for lg in LG),g
    elif ty=='mcq':
        oo=[[t.strip() for t in x.split(';')] for x in z[6:9]]; assert all(len(x)==4 for x in oo),l[:80]; ix=[0,1,2,3]; R.shuffle(ix)
        q={'type':ty,'level':int(z[2]),'answer':ix.index(0),**{lg:{'q':z[3+i],'opts':[oo[i][j] for j in ix],'exp':z[9+i],'detail':[gs(g,lg)]} for i,lg in enumerate(LG)}}
    else:
        v=z[3]=='1'; q={'type':ty,'level':int(z[2]),'answer':v,**{lg:{'q':z[4+i],'exp':Q(*(('Doğru','Vrai','True') if v else ('Yanlış','Faux','False')))[lg]+'. '+z[7+i],'detail':[gs(g,lg)]} for i,lg in enumerate(LG)}}
    add('p-07',q,None,g)
HI={}
for l in rd('hints23.txt'):
    z=l.split('|'); assert 'p:'+z[0] in EP,z[0]; HI['p:'+z[0]]={'h':dict(zip(LG,z[1:4])),'f':dict(zip(LG,z[4:7]))}
# ---------- write
json.dump({'clusters':CLS,'notes':NOTES,'thumbs':TH,'tk':TK,'tech':TECH,'near':NEAR,'conf':CONF,'hints':HI},open(D+'/data23.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
open(REPO+'/data/katalog.js','w',encoding='utf8').write('window.CATALOG_DATA='+json.dumps(C,ensure_ascii=False,separators=(',',':'))+';\n')
RQ={}; 
for x,g in RET:
    for q in EW[x]['q']:
        if not q.startswith('p-0'): RQ.setdefault(q,set()).add(g)
FB={'painting':'sorular-resim.js','sculpture':'sorular-resim.js','animation':'sorular-animasyon.js','performance':'sorular-sahne.js','installation':'sorular-genel.js','newmedia':'sorular-yenimedya.js','photo':'sorular-fotograf.js'}; FN=set(FB.values()); FO={}
for q in OUT: g=next(z for z in q['topics'] if z in BR); FO[q['id']]=FB[BR[g]]
allq=[]
def out(fn,qs): open(REPO+'/data/'+fn,'w',encoding='utf8').write('window.BANKP=(window.BANKP||[]).concat('+json.dumps(qs,ensure_ascii=False,separators=(',',':'))+');\n')
for fn in sorted(os.listdir(REPO+'/data')):
    if not fn.startswith('sorular'): continue
    t=orig('data/'+fn); qs=json.loads(t[t.index('concat(')+7:t.rindex(')')]); ch=0
    assert not any(q['id'].startswith('p-0') for q in qs)
    for q in qs:
        rf=q.get('refs') or []; gg=set(RQ.get(q['id'],()))
        if len(rf)==1: gg|={g for x,g in RET if x==rf[0]}
        for g in sorted(gg):
            if g not in q['topics']: q['topics'].append(g); ch+=1
    if fn in FN: qs=qs+[q for q in OUT if FO[q['id']]==fn]
    allq+=qs
    if ch or fn in FN: out(fn,qs)
    else: open(REPO+'/data/'+fn,'w',encoding='utf8').write(t)
    print(fn,len(qs),'retag',ch)
print(Counter(q['id'][:4] for q in OUT),len(OUT)); print('total',len(allq),len({q['id'] for q in allq}),'works',len(C['works']),'people',len(C['people']))
print(Counter(FO.values()))
print({c['id']:sum(c['g'] in q['topics'] for q in allq) for c in CLS})
