"""Parti 17: cinema clusters -> data/katalog.js (groups, film tags, Yol) + data17.json. Reads the v28 files with `git show 8416823:<path>`."""
import json,subprocess,os,re,sys
D=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.abspath(D+'/../..'); sys.path.insert(0,D)
from parse17 import *; from groups17 import G as NG,F
BASE='8416823'
def orig(p): return subprocess.run(['git','-C',REPO,'show',f'{BASE}:{p}'],capture_output=True,check=True).stdout.decode('utf8')
def loadC():
    s=orig('data/katalog.js'); return json.loads(s[s.index('=')+1:].rstrip().rstrip(';'))
def main():
    C=loadC(); G=C['groups']; EW={w['id']:w for w in C['works']}; EP={p['id']:p for p in C['people']}
    for g,(o,ct,n,s) in NG.items():
        assert g not in G; N=dict(zip(LG,n)); G[g]={'k':'cper','o':o,'n':N,'s':{lg:N[lg]+(' : ' if lg=='fr' else ': ')+t for lg,t in zip(LG,s)},'ct':ct}
    y={'id':'w:yol','t':{'en':'Yol (The Road)','tr':'Yol','fr':'Yol, la permission'},'y':1982,'yp':1,'m':'cinema','r':'anatolia','g':['contemporary'],'lv':2,'q':['r-08-0'],'pl':{},
       'img':{'src':'https://image.tmdb.org/t/p/w1280/ql80H0Lfv2EWTSEZBLyenxa8vj5.jpg','link':'https://www.themoviedb.org/movie/52556','credit':'Film still: Yol (1982)','lic':'© rights holders','from':'TMDB'},
       'src':'r-08-0','ct':'tr','tid':52556,'tp':['cinema','contemporary','r-anatolia'],'c':['p:serif-goren']}
    C['works'].append(y); EW[y['id']]=y
    p={'id':'p:serif-goren','n':{l:'Şerif Gören' for l in LG},'w':['w:yol'],'g':['contemporary'],'m':['cinema'],'by':None,'y':1982,'role':'director'}; C['people'].append(p); EP[p['id']]=p
    CLS=clusters(); films={}
    for c in CLS:
        g=c['g']; assert g in G,g
        films[g]=F.get(g) or [w['id'] for w in C['works'] if w.get('cm')==g or w.get('cper')==g]
        for wid in films[g]:
            w=EW[wid]
            for k in ('g','tp'):
                if g not in w[k]: w[k].append(g)
            for q in w.get('c') or []:
                if g not in EP[q]['g']: EP[q]['g'].append(g)
    N=notes(); th={}
    for c in CLS:
        c['kind']='trad'; c['br']='cinema'; c['a']=[]; c['sig']={}; c['n']=G[c['g']]['n']; fs=films[c['g']]
        for x in c['core']+[c['rep']]+[z['w'] for z in c['cs']]: assert x in fs,(c['id'],x)
        rest=sorted([EW[x] for x in fs if x not in c['core']],key=lambda w:(w.get('lv',3),w['y'])); k=max(3,round(len(rest)*.5)) if len(rest)>4 else len(rest)
        c['w2']=[w['id'] for w in rest[:k]]; c['w3']=[w['id'] for w in rest[k:]]; th[c['id']]=EW[c['rep']]['img']['src'].replace('width=1200','width=800').replace('/w1280/','/w780/')
        print(c['id'],len(c['core']),len(c['w2']),len(c['w3']))
    for x in N: assert x in EW,x
    I=info(); [print('?',k) for k in I if k not in G]
    # notes for every film: hand-written, or the plot sentence already in the bank
    B={}
    for f in sorted(os.listdir(REPO+'/data')):
        if f.startswith('sorular'):
            s=orig('data/'+f); 
            for m in re.finditer(r'concat\((\[.*\])\)',s,re.S): 
                for q in json.loads(m[1]): B[q['id']]=q
    print('bank',len(B)); miss=[]
    PRE={'tr':r"^Film: '.*?' \(\d+\), yönetmen %s\.\s*",'fr':r"^C'est « .*? » (?:de |d')%s \(\d+\)\.\s*",'en':r"^This is '.*?' by %s \(\d+\)\.\s*"}
    for w in C['works']:
        if w['m']!='cinema' or w['id'] in N: continue
        o={}
        for q in w.get('q') or []:
            q=B.get(q)
            if not q or not q['id'].startswith('w-08'): continue
            for lg in LG:
                e=q[lg]['exp']; nm=q[lg]['opts'][q['answer']]; r=re.sub(PRE[lg]%re.escape(nm),'',e)
                if r!=e and len(r)>30: o[lg]=r
        if len(o)==3: N[w['id']]=o
        else: miss.append((w['id'],list(o)))
    # film titles: catalogue entries that kept the English title take the Turkish/French one used in the bank
    TP={'tr':r"^Film: '(.*?)' \(\d{4}\)",'fr':r"^C'est « (.*?) »"}; nt=0
    for w in C['works']:
        if w['m']!='cinema': continue
        for q in w.get('q') or []:
            q=B.get(q)
            if not q or q['type']!='identify': continue
            for lg in ('tr','fr'):
                m=re.match(TP[lg],q[lg]['exp'])
                if m and w['t'].get(lg)==w['t']['en'] and m[1]!=w['t']['en']: w['t'][lg]=m[1]; nt+=1
    print('titles fixed',nt)
    print('notes',len(N),'missing',miss)
    # group descriptions repeated as "note" are not notes
    json.dump({'clusters':CLS,'notes':N,'info':I,'thumbs':th},open(D+'/data17.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    open(REPO+'/data/katalog.js','w',encoding='utf8').write('window.CATALOG_DATA='+json.dumps(C,ensure_ascii=False,separators=(',',':'))+';\n')
    return C,CLS,films,N,B
if __name__=='__main__': main()
