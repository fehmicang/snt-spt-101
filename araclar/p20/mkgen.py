s=open('../p19/gen19.py',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
r('Parti 19: printmaking. Reads v30 files with `git show 21aa559:<path>`; writes data/katalog.js, data/sorular-*.js, data19.json.','Parti 20: architecture outside Europe. Reads v31 files with `git show 2c0b62f:<path>`; writes data/katalog.js, data/sorular-*.js, data20.json.')
r("BASE='21aa559'","BASE='2c0b62f'"); r('Random(1919)','Random(2020)')
for f in ('clusters','people','works','retag','qhand'): r(f"'{f}19.txt'",f"'{f}20.txt'")
for f in ('near','tech','data'): r(f'/{f}19.json',f'/{f}20.json')
a=s.index("CUL={'anonde'"); b=s.index("RT={'europe'"); s=s[:a]+"""CUL={l.split('|')[0]:l.split('|',1)[1].replace('|',';') for l in rd('cul20.txt')}
CC={l.split('|')[0]:dict(zip(LG,l.split('|')[1:])) for l in rd('countries20.txt')}
def place(w,pl):   # "city tr/fr/en@CC"
    t,cc=pl.split('@'); t=t.split('/'); t=dict(zip(LG,t if len(t)==3 else t*3))
    if cc: w['cc']=cc
    w['pl']={lg:t[lg]+(', '+CC[cc][lg] if cc and CC[cc][lg]!=t[lg] else '') for lg in LG}; CITY[w['id']]=t
CITY={}
"""+s[b:]
r("med='print'","med='arch'"); r("'role':'artist'","'role':'architect'")
r("'africa':'r-africa'}","'africa':'r-africa','southasia':'r-southasia','oceania':'r-other','middleeast':'r-islam'}")
a=s.index('def per(y)'); b=s.index('def fp(f)'); s=s[:a]+"""def per(y): return 'ancient' if y<500 else 'medieval' if y<1400 else 'renaissance' if y<1600 else 'baroque' if y<1780 else 'c19' if y<1900 else 'modern' if y<1945 else 'postwar' if y<1980 else 'contemporary'
DYN={'safavid':'safavid','timur':'timurid','qajar':'qajar','mughal':'mughal','selj':'seljuk','tang':'tang','ming':'ming','qing':'qing','heian':'heian','edojp':'edo','ilkh':'ilkhanid'}
def more(r,y,g,cre): 
    d=DYN.get(cre.lstrip('@')) ; return [d] if d and not (g=='a-sel' and d=='ilkhanid') else []
"""+s[b:]
r("m='print'\n    w={","m='arch'\n    w={")
r("'g':[per(y if r=='europe' else max(y,1800)),","'g':[per(y),")
r("'img':{'src':fp(f),'link':'https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(f.replace(' ','_')),'from':'Wikimedia Commons','credit':'Image: Wikimedia Commons'}}","}\n    if f[:3]=='wk:': w['wk']=f[3:]\n    else: w['img']={'src':fp(f),'link':'https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(f.replace(' ','_')),'from':'Wikimedia Commons','credit':'Image: Wikimedia Commons'}")
r("else: w['c']=['p:'+cre]","else: w['c']=['p:'+x for x in cre.split('+')]")
r("if pl: w['pl']={x:pl for x in LG}","place(w,pl)")
r("list(dict.fromkeys(w['g']+[m]+","list(dict.fromkeys(w['g']+['architecture']+")
a=s.index("for w in C['works']:   # every older print"); b=s.index("for l in rd('retag20.txt')"); s=s[:a]+s[b:]
r("key,g,tk,a,b,c=l.split('|')","key,g,tk,a,b,c,pl=l.split('|')"); r("RET.append((w['id'],g))","RET.append((w['id'],g)); place(w,pl)\n    if not w.get('c') and w.get('cu') and not w.get('cul') and w['cu'] in CU3: w['cul']=CU3[w['cu']]")
r("RET=[]\n","""RET=[]
CU3={k:dict(zip(LG,v.split('|')+[k])) for k,v in {'Mesopotamia':'Babil (Mezopotamya)|Babylone (Mésopotamie)','Nabataeans':'Nebatiler|Nabatéens','Umayyads':'Emeviler|Omeyyades','Abbasids':'Abbasiler|Abbassides','Islamic architecture':'İslam mimarlığı|Architecture islamique','Tulunids':'Tolunoğulları|Toulounides','Seljuk architecture':'Selçuklu mimarlığı|Architecture seldjoukide','Timurid architecture':'Timurlu mimarlığı|Architecture timouride','Safavid architecture':'Safevi mimarlığı|Architecture safavide','Maurya and Shunga periods':'Maurya ve Şunga dönemleri|Époques Maurya et Shunga','India':'Hindistan|Inde','Chola dynasty':'Çola Hanedanı|Dynastie Chola','Delhi Sultanate':'Delhi Sultanlığı|Sultanat de Delhi','Mughal architecture':'Babür mimarlığı|Architecture moghole','Southeast Asia':'Şailendra Hanedanı (Cava)|Dynastie Shailendra (Java)','Khmer Empire':'Khmer İmparatorluğu|Empire khmer','Japan':'Japonya|Japon','Teotihuacan':'Teotihuacan|Teotihuacan','Maya':'Mayalar|Mayas','Andean cultures':'İnkalar|Incas','Shona people':'Shona halkı|Peuple shona','Era of King Lalibela':'Kral Lalibela dönemi|Règne du roi Lalibela','Malian master masons':'Malili duvar ustaları|Maîtres maçons maliens'}.items()}
""")
# dates before the common era
r("def yy(w,lg): return ({'tr':'yaklaşık ','fr':'vers ','en':'c. '}[lg] if w.get('yp') else '')+str(w['y'])","def ys(y,lg): return str(y) if y>0 else {'tr':f'MÖ {-y}','fr':f'{-y} av. J.-C.','en':f'{-y} BCE'}[lg]\ndef yy(w,lg): return ({'tr':'yaklaşık ','fr':'vers ','en':'c. '}[lg] if w.get('yp') else '')+ys(w['y'],lg)")
r("def era(y): d=","""def rom(n):
    o=''
    for v,t in((10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')):
        while n>=v: o+=t; n-=v
    return o
def era(y):
    if y<1800:
        b=y<0; n=(abs(y)-1)//100+1; th='th' if n%100 in(11,12,13) else {1:'st',2:'nd',3:'rd'}.get(n%10,'th')
        return {'tr':('MÖ ' if b else '')+f'{n}. yüzyıl','fr':rom(n)+('er' if n==1 else 'e')+' siècle'+(' av. J.-C.' if b else ''),'en':f'{n}{th} century'+(' BCE' if b else '')}
    return dec(y)
def dec(y): d=""")
r("m=w['m'] if w else BR[g]","m='arch'"); r("+['print']+","+['architecture']+")
r("""{'tr':f"Eser: '""","""{'tr':f"Yapı: '""")
r("'Bu baskı hangi döneme, akıma ya da geleneğe ait?','À quelle période, quel courant ou quelle tradition appartient cette estampe ?','Which period, movement or tradition does this print belong to?'","'Bu yapı hangi mimarlık geleneğine ya da dönemine ait?','À quelle tradition ou période architecturale appartient cet édifice ?','Which architectural tradition or period does this building belong to?'")
r("'Bu baskı kimin eseri?','De qui est cette estampe ?','Who made this print?'","'Bu yapıyı kim tasarladı?','Qui a conçu cet édifice ?','Who designed this building?'")
a=s.index("CF='wood:chi"); b=s.index("CT=Counter()"); s=s[:a]+"""IS=['eiv','muq','tile','dom','bri','con','she']
CF={'cor':['dry','pyr','post','rock','bri','stu'],'mud':['bri','ree','pyr','wood','win','con','she','eiv'],'rock':['post','dry','pyr','cor','mud'],'pyr':['dry','cor','mud','stu','post','bri','rock'],'dou':['wood','tile','bri','win'],'wood':['dou','ree','win','mud','tile'],'post':['dry','rock','cor','pyr','wood'],'dry':['cor','pyr','post','rock','mud'],
'eiv':IS+['mud','dry','win'],'muq':IS+['wood','cor'],'tile':IS+['wood'],'dom':IS+['stu'],'bri':IS+['mud','pyr','stu','cor','post','win'],'stu':['pyr','dom','bri','she','cor'],'con':['she','exo','win','post','dom'],'she':['con','dom','exo','stu','win'],'exo':['con','she','win','wood','tile'],'win':['mud','bri','con','ree','exo','she','wood','cor'],'ree':['wood','mud','win','she','eiv']}
CONF={'k-'+k:['k-'+z for z in v if z!=k] for k,v in CF.items()}; assert set(CONF)==set(TECH),set(CONF)^set(TECH)
"""+s[b:]
r("tk=w['tk']; m='print'","tk=w['tk']; m='arch'"); r("if CT[g,tk]>2","if CT[g,tk]>2 or (tk=='k-con' and CT[g,tk]>1)")
r("'Bu baskı hangi teknikle yapıldı?','Avec quelle technique cette estampe a-t-elle été réalisée ?','Which technique was used for this print?'","'Bu yapıda öne çıkan yapım yöntemi ya da öğe hangisi?','Quel procédé ou élément de construction domine dans cet édifice ?','Which building method or element stands out in this building?'")
r(" and w['m']=='print' and not set"," and w['m']=='arch' and w['id'] in NOTES and not set")
r("'Hangisi bu gruba ait değil: {nm(g,lg)}?'","'Hangi yapı bu gruba ait değil: {nm(g,lg)}?'") ; r("Laquelle de ces œuvres n'appartient","Lequel de ces édifices n'appartient"); r("Which one does not belong","Which building does not belong")
# matching: anonymous buildings with places, modern ones with architects
a=s.index("    pool=[x for x in fs if x in NEW]; R.shuffle(pool); sel=[]"); b=s.index("    ys={}\n"); s=s[:a]+"""    modern=g in('a-lam','a-sam','a-waf','a-eam'); pool=[x for x in fs if x in CITY]; R.shuffle(pool); sel=[]; seen=set()
    lab=(lambda w,lg:cn(w,lg)) if modern else (lambda w,lg:w['pl'][lg])
    for x in pool:
        w=EW[x]; k=lab(w,'en')
        if k in seen or (modern and not w.get('c')): continue
        if any(t.lower() in ttl(w,lg).lower() for lg in LG for t in ([p.split()[-1] for p in cn(w,lg).split(' & ')] if modern else re.split(r'[ ,()]+',CITY[x][lg])) if len(t)>3): continue
        seen.add(k); sel.append(w)
        if len(sel)==4: break
    if len(sel)==4:
        q=add('v-05',{'type':'match','level':4,**{lg:{'q':(Q('Yapıları mimarlarıyla eşleştir.','Associe chaque édifice à son architecte.','Match each building with its architect.') if modern else Q('Yapıları bulundukları yerle eşleştir.','Associe chaque édifice à son lieu.','Match each building with its place.'))[lg],'left':[f'{ttl(w,lg)} ({ys(w["y"],lg)})' for w in sel],'right':[lab(w,lg) for w in sel],'notes':[NOTES[w['id']][lg] for w in sel],'exp':f'{nm(g,lg)}. '+'; '.join(f'{ttl(w,lg)} = {lab(w,lg)}' for w in sel)+'.'} for lg in LG}},None,g); q['refs']=[w['id'] for w in sel]
"""+s[b:]
r("    for x in fs: ys.setdefault(EW[x]['y'],x)","    for x in fs: yd.setdefault(EW[x]['y'],x)"); r("    ys={}\n","    yd={}\n"); r("yk=sorted(ys)","yk=[] if g=='a-ver' else sorted(yd)"); r("EW[ys[y]]","EW[yd[y]]")
r("best[0]>=2","best[0]>=3"); r("[str(w['y']) for w in ws]","[ys(w['y'],'en') for w in ws]")
r("'Bu eserleri eskiden yeniye sırala.','Classe ces œuvres de la plus ancienne à la plus récente.','Put these works in order, oldest first.'","'Bu yapıları eskiden yeniye sırala.','Classe ces édifices du plus ancien au plus récent.','Put these buildings in order, oldest first.'")
# country question
r("# v-04 odd one out","""# v-08 which country today?
CP={'a-egy':2,'a-sel':1,'a-chn':2,'a-ind':3}
for c in CLS:
    g=c['g']; near=[EW[x].get('cc') for z in [g]+NEAR[g] for x in OF[z]]; near=[z for z in dict.fromkeys(near) if z]
    L=[x for x in OF[g] if EW[x].get('cc') and x in NEW]; R.shuffle(L); used=Counter(); k=0
    for x in L:
        w=EW[x]; cc=w['cc']
        if used[cc]>=2 or k>=CP.get(g,6): continue
        if any(CC[cc][lg].lower()[:5] in ttl(w,lg).lower() for lg in LG): continue
        used[cc]+=1; k+=1; pool=[z for z in near if z!=cc]; a,o=pick(cc,R.sample(pool[:9],3),lambda z,lg:CC[z][lg])
        add('v-08',{'type':'identify','level':w['lv'],'where':1,'answer':a,**{lg:{'q':Q('Bu yapı bugün hangi ülkede?','Dans quel pays actuel se trouve cet édifice ?','In which present-day country is this building?')[lg],'opts':o[lg],'exp':ex(w,lg)+' '+w['pl'][lg]+'.','detail':[NOTES[x][lg]]} for lg in LG}},w,g)
# v-04 odd one out""")
r("'Ben hangi baskı dönemi ya da geleneğiyim?','Quelle période ou quelle tradition de l\\'estampe suis-je ?','Which period or tradition of printmaking am I?'","'Ben hangi mimarlık dönemi ya da geleneğiyim?','Quelle période ou tradition architecturale suis-je ?','Which architectural period or tradition am I?'")
s=s.replace("'u-0","'j-0").replace("'v-0","'j-0")
a=s.index("allq=[]\ndef out"); b=s.index("print(Counter(q"); s=s[:a]+"""allq=[]
def out(fn,qs): open(REPO+'/data/'+fn,'w',encoding='utf8').write('window.BANKP=(window.BANKP||[]).concat('+json.dumps(qs,ensure_ascii=False,separators=(',',':'))+');\\n')
for fn in sorted(os.listdir(REPO+'/data')):
    if not fn.startswith('sorular'): continue
    t=orig('data/'+fn); qs=json.loads(t[t.index('concat(')+7:t.rindex(')')]); ch=0
    assert not any(q['id'].startswith('j-0') for q in qs)
    for q in qs:
        rf=q.get('refs') or []; gg=set(RQ.get(q['id'],()))
        if len(rf)==1: gg|={g for x,g in RET if x==rf[0]}
        for g in sorted(gg):
            if g not in q['topics']: q['topics'].append(g); ch+=1
    if fn=='sorular-mimari.js': qs=qs+OUT
    allq+=qs
    if ch or fn=='sorular-mimari.js': out(fn,qs)
    else: open(REPO+'/data/'+fn,'w',encoding='utf8').write(t)
    print(fn,len(qs),'retag',ch)
"""+s[b:]
open('gen20.py','w',encoding='utf8').write(s)
s=open('gen20.py',encoding='utf8').read()
r("if CT[g,tk]>2 or (tk=='k-con' and CT[g,tk]>1)","if CT[g,tk]>(2 if tk=='k-dou' else 1)")
r("    a,o=pick(tk,R.sample(pool,3),lambda k,lg:TECH[k][lg])","    NW={'k-con','k-she','k-exo'}; pool=[k for k in pool if (k in('k-mud','k-bri','k-ree','k-wood','k-dry','k-rock','k-tile') if w['y']>1900 else k not in NW)]; assert len(pool)>=3,(x,pool)\n    a,o=pick(tk,R.sample(pool,3),lambda k,lg:TECH[k][lg])")
r("[q['id'] for q in C['people'] if q['id']!=p and","[q['id'] for q in C['people'] if q['id'] not in w['c'] and")
r("or k>=CP.get(g,6)","or k>=CP.get(g,4)")
open('gen20.py','w',encoding='utf8').write(s)
