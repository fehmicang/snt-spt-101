import re
s=open('../p20/gen20.py',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
s=s.replace('Parti 20: architecture outside Europe. Reads v31 files with `git show 2c0b62f:<path>`','Parti 21: performance, installation, new media, photography. Reads v32 files with `git show 5195aa5:<path>`')
r("BASE='2c0b62f'","BASE='5195aa5'"); r('Random(2020)','Random(2121)')
for f in ('clusters','people','works','retag','qhand','cul','countries'): r(f"'{f}20.txt'",f"'{f}21.txt'")
r('/data20.json','/data21.json')
r("json.load(open(D+'/tech20.json',encoding='utf8'))","TECH"); r("json.load(open(D+'/near20.json'))","{l.split(':')[0]:l.split(':')[1].split(',') for l in rd('near21.txt')}")
r("CUL={l.split","MOF={'performance':'performance','installation':'concept','newmedia':'newmedia','photo':'photo'}\nPF={'s':'performance','t':'concept','o':'newmedia','k':'newmedia','e':'newmedia','z':'newmedia','v':'newmedia'}\nTECH={}\nfor l in rd('tech21.txt'):\n    k,a,b,c,d,e,f=l.split('|'); TECH[k]={'m':PF.get(k.split('-')[0]) if '-' in k else 'photo','tr':a,'fr':b,'en':c,'xtr':d,'xfr':e,'xen':f}\nT18=json.load(open(D+'/../p18/tech18.json',encoding='utf8')); TALL={**T18,**TECH}\nCUL={l.split")
r("assert g not in G; y0","NEWG=g not in G; assert NEWG or g=='f-straight',g; y0")
i=s.index("    G[g]={'k':'smov'"); j=s.index("    CLS.append("); blk=s[i:j]; s=s[:i]+"    if NEWG:\n    "+blk+s[j:]
r("BR={c['g']:c['br'] for c in CLS}","BR={c['g']:c['br'] for c in CLS}; BR['f-pict']='photo'")
r("med='arch'","med=None"); r("'m':[med]","'m':[]"); r("'role':'architect'","'role':'photographer' if 'p' in fl else 'artist'")
r("    t,cc=pl.split('@'); t=t.split('/')","    t,cc=pl.split('@')\n    if not t: return\n    t=t.split('/')")
i=s.index("DYN={"); j=s.index("def fp(f)"); s=s[:i]+"""def more(r,y,g,cre):
    o=[]
    if cre in('ai-weiwei','cai-guo-qiang'): o.append('chinacont')
    if cre=='malevich': o.append('suprematism')
    return o
"""+s[j:]
r("m='arch'\n    w={","m=MOF[BR[g]]\n    w={")
r("+['architecture']+([RT[r]]","+[BR[g]]+([RT[r]]")
r("NOTES[w['id']]=dict(zip(LG,(a,b,c))); RET.append","NOTES[w['id']]=dict(zip(LG,(a,b,c))); HAD=g in w['g']; RET.append"); r("    w['g'].append(g)\n","    if not HAD: w['g'].append(g)\n")
r("    if ap: w['yp']=1","    if ap: w['yp']=1\n    if g in('pf-asia','pf-mask') or (g=='pf-tr' and y>1900): w['nd']=1")
# questions
r("m='arch'\n    q.setdefault","m=w['m'] if w else MOF[BR[g]]\n    q.setdefault"); r("+['architecture']+((w.get('tp')","+[BR[g]]+((w.get('tp')")
r("f\"Yapı: '","f\"Eser: '")
i=s.index("WQ=Q("); j=s.index("for x,g in PAIRS:"); s=s[:i]+"""WQ={'performance':Q('Bu gösteri ya da sahne işi hangi gruba ait?','À quel groupe appartient cette performance ou création scénique ?','Which group does this performance or stage work belong to?'),'installation':Q('Bu enstalasyon hangi gruba ait?','À quel groupe appartient cette installation ?','Which group does this installation belong to?'),
 'newmedia':Q('Bu iş ya da aygıt hangi yeni medya alanına ait?','À quel domaine des nouveaux médias appartient cette œuvre ou cet appareil ?','Which field of new media does this work or device belong to?'),'photo':Q('Bu fotoğraf hangi döneme ya da akıma ait?','À quelle période ou à quel courant appartient cette photographie ?','Which period or movement does this photograph belong to?')}
"""+s[j:]
r("'q':WQ[lg]","'q':WQ[BR[g]][lg]")
r("cand=[z for z in NEAR[g] if z not in w['g']]","cand=[z for z in NEAR[g] if z not in w['g']]; assert len(cand)>=3,(x,g)")
r("for x in NEW:\n    w=EW[x]; g=next((z for z in w['g'] if z in BR))\n    if not w.get('c'): continue","WC=Counter(); NW2=NEW[:]; R.shuffle(NW2)\nfor x in NW2:\n    w=EW[x]; g=next((z for z in w['g'] if z in BR))\n    if not w.get('c') or WC[g]>=(8 if g=='f-afr' else 6) or g in('n-syn','n-vr','n-opt') and WC[g]>=3: continue\n    WC[g]+=1")
r("""    a,o=pick(p,d,lambda z,lg:EP[z]['n'][lg])""","""    assert len(d)==3,(x,d)\n    a,o=pick(p,d,lambda z,lg:EP[z]['n'][lg])""")
r("'Bu yapıyı kim tasarladı?','Qui a conçu cet édifice ?','Who designed this building?'","*WHO[BR[g]]")
r("WC=Counter()","WHO={'performance':('Bu iş kimin adıyla anılır?','À quel nom cette création est-elle associée ?','Whose name is linked to this work?'),'installation':('Bu enstalasyon kimin?','De qui est cette installation ?','Who made this installation?'),'newmedia':('Bu iş ya da aygıt kimin?','De qui est cette œuvre ou cet appareil ?','Who made this work or device?'),'photo':('Bu fotoğrafı kim çekti?','Qui a pris cette photographie ?','Who took this photograph?')}\nWC=Counter()")
i=s.index("IS=['eiv'"); j=s.index("CT=Counter()"); s=s[:i]+"""CF={'s-kuk':['s-mak'],'s-mak':['s-kuk'],'s-yuz':['s-mas','s-kos','s-but'],'s-mas':['s-yuz','s-kos','s-dan'],'s-kos':['s-isi','s-dan','s-mas','s-dek'],'s-isi':['s-kos','s-dan'],'s-but':['s-dan','s-yuz'],'s-dan':['s-isi','s-kos','s-but','s-don','s-kat','s-mas','s-dek'],'s-don':['s-dan'],'s-kat':['s-dan'],'s-dog':['s-tek'],'s-tek':['s-dog'],
't-tul':['t-kum','t-ipl'],'t-kum':['t-tul','t-ipl'],'t-ipl':['t-tul','t-kum'],'t-suu':['t-sis','t-cam'],'t-dem':['t-pir'],'t-pir':['t-dem'],'t-ayn':['t-cam','t-gra'],'t-cam':['t-ayn'],'t-gra':['t-ayn','t-bet'],'t-bet':['t-gra'],'t-bos':['t-san'],'t-san':['t-bos'],
'o-prj':['o-kar','o-cam'],'o-kar':['o-prj'],'o-cam':['o-prj'],'k-hav':['k-ruz'],'k-ruz':['k-hav'],'v-ste':['v-gos'],'v-gos':['v-ste'],'z-ruz':['z-met'],'z-met':['z-ruz'],'chr':['alb','gel','mon'],'str':['gel']}
CONF={k:v for k,v in CF.items()}; [CONF.setdefault(k,[]) for k in TECH]
FAM={'kin':'k','chr':'ph','str':'ph'}
fam=lambda k:FAM.get(k) or (k.split('-')[0] if '-' in k else 'ph')
"""+s[j:]
r("m='arch'\n    if not tk: continue","m=w['m']\n    if not tk or tk in('alb','gel','s-dan','kin'): continue")
i=s.index("    if CT[g,tk]>("); j=s.index("    a,o=pick(tk,R.sample(pool,3),lambda k,lg:TECH[k][lg])"); s=s[:i]+"""    TG[g]+=1
    if CT[g,tk]>1 or TG[g]>(8 if g=='pf-tr' else 4 if g[:2]!='f-' else 3): continue
    pool=[k for k in TALL if fam(k)==fam(tk) and k!=tk and k not in CONF[tk] and (TALL[k]['m']==m or k in TECH)] if tk in TECH else [k for k in T18 if T18[k]['m']==m and k!=tk and k not in('alb','gel')]
    if fam(tk)=='ph': pool=[k for k in pool if k in('dag','cya','aut','xra','spa','dig','pgm','chr','str') and not (tk=='aut' and k in('tri','kod'))]
    assert len(pool)>=3,(x,tk,pool)
"""+s[j:]
r("CT=Counter()","CT=Counter(); TG=Counter()"); r("lambda k,lg:TECH[k][lg])","lambda k,lg:TALL[k][lg])"); r("ex(w,lg)+' '+TECH[tk]['x'+lg]","ex(w,lg)+' '+TALL[tk]['x'+lg]"); r("not tk or tk in TECH,tk","not tk or tk in TALL,tk")
r("'Bu yapıda öne çıkan yapım yöntemi ya da öğe hangisi?','Quel procédé ou élément de construction domine dans cet édifice ?','Which building method or element stands out in this building?'","*TQ[BR[g]]")
r("CF={'s-kuk'","TQ={'performance':('Bu gösterinin temel aracı hangisi?','Quel est le moyen principal de ce spectacle ?','What is the main means used in this performance?'),'installation':('Bu enstalasyonun ana malzemesi hangisi?','Quel est le matériau principal de cette installation ?','What is the main material of this installation?'),'newmedia':('Bu iş ya da aygıt neyle çalışır?','Sur quoi repose cette œuvre ou cet appareil ?','What does this work or device rely on?'),'photo':('Bu fotoğraf hangi teknikle yapıldı?','Avec quelle technique cette photographie a-t-elle été réalisée ?','Which technique was used for this photograph?')}\nCF={'s-kuk'")
# country only for the tradition groups and memorials
r("for c in CLS:\n    g=c['g']; near=[EW[x].get('cc')","for c in CLS:\n    if c['g'] not in('pf-asia','pf-mask','in-mem'): continue\n    g=c['g']; near=[EW[x].get('cc')"); r("near=[z for z in dict.fromkeys(near) if z]","near=[z for z in dict.fromkeys(near) if z and z in CC]")
r("'Bu yapı bugün hangi ülkede?','Dans quel pays actuel se trouve cet édifice ?','In which present-day country is this building?'","*(('Bu anıt hangi ülkede?','Dans quel pays se trouve ce mémorial ?','In which country is this memorial?') if g=='in-mem' else ('Bu gelenek hangi ülkeden?','De quel pays vient cette tradition ?','Which country does this tradition come from?'))")
r("for k in range(2):","for k in range(1):"); r("w['m']=='arch' and w['id'] in NOTES","w['id'] in NOTES")
r("Hangi yapı bu gruba","Hangisi bu gruba"); r("Lequel de ces édifices n'appartient","Laquelle de ces œuvres n'appartient"); r("Which building does not belong","Which one does not belong")
r("modern=g in('a-lam','a-sam','a-waf','a-eam')","modern=g not in('pf-asia','pf-mask','pf-tr')")
r("'Yapıları mimarlarıyla eşleştir.','Associe chaque édifice à son architecte.','Match each building with its architect.'","'Eserleri yapanlarla eşleştir.','Associe chaque œuvre à son auteur.','Match each work with its maker.'"); r("'Yapıları bulundukları yerle eşleştir.','Associe chaque édifice à son lieu.','Match each building with its place.'","'Gelenekleri yerleriyle eşleştir.','Associe chaque tradition à son lieu.','Match each tradition with its place.'")
r("'left':[f'{ttl(w,lg)} ({ys(w[\"y\"],lg)})' for w in sel]","'left':[f'{ttl(w,lg)}'+('' if w.get('nd') else f' ({ys(w[\"y\"],lg)})') for w in sel]")
r("yk=[] if g=='a-ver' else","yk=[] if g in('pf-asia','pf-mask','pf-tr') else")
r("'Bu yapıları eskiden yeniye sırala.','Classe ces édifices du plus ancien au plus récent.','Put these buildings in order, oldest first.'","'Bunları eskiden yeniye sırala.','Classe du plus ancien au plus récent.','Put these in order, oldest first.'")
r("'Ben hangi mimarlık dönemi ya da geleneğiyim?','Quelle période ou tradition architecturale suis-je ?','Which architectural period or tradition am I?'","'Ben hangi grubum?','Quel groupe suis-je ?','Which group am I?'")
s=s.replace("'j-0","'n-0")
r("    if fn=='sorular-mimari.js': qs=qs+OUT","    if fn in FN: qs=qs+[q for q in OUT if FO[q['id']]==fn]"); r("if ch or fn=='sorular-mimari.js': out","if ch or fn in FN: out")
r("allq=[]\ndef out","FB={'performance':'sorular-sahne.js','installation':'sorular-genel.js','newmedia':'sorular-yenimedya.js','photo':'sorular-fotograf.js'}; FN=set(FB.values()); FO={}\nfor q in OUT: g=next(z for z in q['topics'] if z in BR); FO[q['id']]=FB[BR[g]]\nallq=[]\ndef out")
r("print({c['id']:sum","print(Counter(FO.values()))\nprint({c['id']:sum")
open('gen21.py','w',encoding='utf8').write(s)
