import re
s=open('../p21/gen21.py',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
s=s.replace('Parti 21: performance, installation, new media, photography. Reads v32 files with `git show 5195aa5:<path>`','Parti 22: animation, performance, installation, new media. Reads v33 files with `git show f10b29b:<path>`')
r("BASE='5195aa5'","BASE='f10b29b'"); r('Random(2121)','Random(2222)')
for f in ('clusters','people','works','retag','qhand','cul','countries','near','tech'): s=s.replace(f"'{f}21.txt'",f"'{f}22.txt'")
r('/data21.json','/data22.json'); s=s.replace("'n-0","'o-0")
OLD="('anupa','anren','anindie')"
r("NEWG or g=='f-straight'",f"NEWG or g in{OLD}"); r("; BR['f-pict']='photo'","")
r("MOF={","MOF={'animation':'animation',"); r("PF={","PF={'a':'animation','m':'newmedia','g':'newmedia','y':'newmedia','l':'newmedia','x':'newmedia',")
r("TALL={**T18,**TECH}","O21=json.load(open(D+'/../p21/data21.json',encoding='utf8')); TALL={**T18,**O21['tech'],**TECH}; assert not set(TECH)&(set(T18)|set(O21['tech']))")
i=s.index("def more("); j=s.index("def fp(f)"); s=s[:i]+"def more(r,y,g,cre): return ['chinacont'] if cre=='song-dong' else []\n"+s[j:]
r("    if f[:3]=='wk:': w['wk']=f[3:]","""    if f[:3]=='tm:':
        tid,pth=f[3:].split(':'); w['img']={'src':'https://image.tmdb.org/t/p/w1280/'+pth,'link':'https://www.themoviedb.org/'+tid,'credit':f"Film still: {w['t']['en']} ({y})",'lic':'© rights holders','from':'TMDB'}; w['tid']=int(tid.split('/')[1]); w['am']=g; w['ct']=pl[1:].lower(); w['cc']=pl[1:]; w['tq']={'a-cgi':'cgi','a-cel':'cel','a-lim':'cel','a-kes':'cutout','a-stp':'stop','a-rot':'roto','a-kar':'mixed','a-mur':'paint'}.get(tk,'drawn')
        if tid[:2]=='tv': w['tv']=1
    elif f[:3]=='wk:': w['wk']=f[3:]""")
r("if g in('pf-asia','pf-mask') or (g=='pf-tr' and y>1900): w['nd']=1","if g=='pf-soc' and y>1960: w['nd']=1")
r("NOTES={}; TK={}","NOTES={}; NOLD=O21['notes']; TK={}")
r("if w.get('tp') and g not in w['tp']","if w.get('tp') and BR[g] not in w['tp']: w['tp'].append(BR[g])\n    if w.get('tp') and g not in w['tp']")
AN=("'animation':Q('Bu film ya da dizi hangi gruba ait?','À quel groupe appartient ce film ou cette série ?','Which group does this film or series belong to?'),")
r("WQ={","WQ={"+AN); r("WHO={","WHO={'animation':('Bu animasyonun yaratıcısı ya da yönetmeni kim?','Qui a créé ou réalisé cette animation ?','Who created or directed this animation?'),"); r("TQ={","TQ={'animation':('Bu animasyon hangi teknikle yapıldı?','Avec quelle technique cette animation est-elle faite ?','Which technique was used for this animation?'),")
r("WC[g]>=(8 if g=='f-afr' else 6) or g in('n-syn','n-vr','n-opt') and WC[g]>=3","WC[g]>=(4 if g in('n-lab','n-tel','n-sky','n-scr') else 6)")
r("CF={'s-kuk'","""CF={'s-acr':['s-uca','s-iki','s-atl'],'s-iki':['s-acr','s-tek'],'s-atl':['s-acr'],'s-ayk':['s-dan','s-kos','s-tek2'],'s-yer':['s-dan','s-kat'],'s-ayv':['s-dan','s-tek2'],'s-cif':['s-dan','s-don'],'s-tek2':['s-dan','s-ayv','s-ayk'],'s-rea':['s-dek','s-bos'],'s-isk':['s-bos','s-dek'],'s-bos':['s-isk','s-dek'],'s-mek':['s-dek','s-isk'],'s-kal':['s-kat'],'s-ill':[],'s-kac':['s-ill'],'s-yab':[],
't-cim':['t-bet','t-kir'],'t-kir':['t-ser','t-cim'],'t-ahs':['t-bam','t-alc'],'t-alc':['t-ahs','t-bul'],'t-bam':['t-ahs'],'t-bul':['t-alc'],'t-cop':['t-kap','t-pla'],'t-mut':['t-dem'],'t-rec':['t-pla'],'t-tas':['t-gra'],'t-sim':['t-ini','t-pla'],'t-bro':['t-pir'],'t-org':['t-ipl'],'t-sis2':['t-cam','t-kap'],'t-bis2':['t-bis'],
'm-yay':['m-kam'],'m-kam':['m-yay'],'g-far':['g-kal','g-pik'],'g-pik':['g-far'],'l-prj':['l-isi'],'l-isi':['l-prj'],'l-led':['l-suu'],'x-tup':['x-led'],'x-led':['x-tup'],'x-amp':['x-led'],
'a-lim':['a-cel','a-gra'],'a-cel':['a-lim','a-rot'],'a-gra':['a-lim','a-dij','a-cel'],'a-dij':['a-lim','a-cel','a-gra'],'a-kar':['a-rot','a-stp','a-cel'],'a-rot':['a-cel','a-kar'],'a-mur':[],'a-kes':['a-dij','a-stp'],
's-kuk'""")
r("'s-dek':" if "'s-dek':" in s else "'s-don':['s-dan']","'s-dek':['s-mek','s-isk','s-rea','s-bos'],'s-don':['s-dan']") 
r("'s-kos':['s-isi','s-dan','s-mas','s-dek']","'s-kos':['s-isi','s-dan','s-mas','s-dek','s-ayk']"); r("'t-bet':['t-gra']","'t-bet':['t-gra','t-cim']"); r("'t-kum':['t-tul','t-ipl']","'t-kum':['t-tul','t-ipl']")
r("(TALL[k]['m']==m or k in TECH)","(TALL[k]['m']==m or k in TECH or k in O21['tech'])")
r("TG[g]>(8 if g=='pf-tr' else 4 if g[:2]!='f-' else 3)","TG[g]>(8 if g in('in-obj','in-eco') else 6)")
# TG counts only distinct means
r("""    g=next(z for z in w['g'] if z in BR); CT[g,tk]+=1
    TG[g]+=1
    if CT[g,tk]>1 or""","""    g=next(z for z in w['g'] if z in BR); CT[g,tk]+=1
    if CT[g,tk]>1: continue
    TG[g]+=1
    if""")
r("if c['g'] not in('pf-asia','pf-mask','in-mem'): continue","if c['g'] not in('pf-soc','in-env','ansouth','anasia'): continue")
r("if g=='in-mem' else (","if g=='in-env' else ('Bu film ya da dizi hangi ülkeden?','De quel pays vient ce film ou cette série ?','Which country does this film or series come from?') if BR[g]=='animation' else ("); r("'Bu anıt hangi ülkede?','Dans quel pays se trouve ce mémorial ?','In which country is this memorial?'","'Bu yer hangi ülkede?','Dans quel pays se trouve ce lieu ?','In which country is this place?'")
r("+w['pl'][lg]+'.'","+(w.get('pl') or CC[cc])[lg]+'.'")
r("and w['id'] in NOTES and","and (w['id'] in NOTES or w['id'] in NOLD) and"); r("for k in range(1):","for k in range(2):")
r("pool=[x for x in fs if x in CITY]","pool=[x for x in fs if x in CITY or BR[g]=='animation']")
r("modern=g not in('pf-asia','pf-mask','pf-tr')","modern=g!='pf-soc'"); r("yk=[] if g in('pf-asia','pf-mask','pf-tr') else","yk=[] if g=='pf-soc' else")
r("FB={","FB={'animation':'sorular-animasyon.js',")
r("out(fn,qs)\n    else","out(fn,qs)\n    else",1)
r("if tk in TECH else [k for k in T18","if tk in TECH or tk in O21['tech'] else [k for k in T18")
r('[CONF.setdefault(k,[]) for k in TECH]','[CONF.setdefault(k,[]) for k in TALL]')
r('for w in C[\'works\'] if g in w[\'g\']] for g in BR}','for w in C[\'works\'] if g in w[\'g\']] for g in G}')
r('    if not t: return','    if cc: w[\'cc\']=cc\n    if not t: return')
open('gen22.py','w',encoding='utf8').write(s)
